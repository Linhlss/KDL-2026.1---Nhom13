"""Discover OPM releases and atomically add the earliest complete missing report month."""

import argparse
from datetime import UTC, datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from uuid import uuid4

import pyarrow.compute as pc
import pyarrow.parquet as pq

from g2_model import build_model
from g2_pipeline import FAMILIES, ROOT, connect, resolve_config, safe_error, source_load, validate_month, verify_file


API = "https://data.opm.gov/api/v1/files"
MONTH_PATTERN = r"^[0-9]{4}(0[1-9]|1[0-2])$"


def open_opm(url):
    return urlopen(Request(url, headers={"User-Agent": "DW-BI-Nhom13 OPM release updater"}), timeout=120)


def catalog():
    releases = {}
    for family in FAMILIES:
        with open_opm(f"{API}/{family}?{urlencode({'current': 'true'})}") as response:
            items = json.load(response)
        if not isinstance(items, list):
            raise ValueError(f"OPM returned an invalid release list for {family}")
        for item in items:
            month = validate_month(f"{int(item['year']):04d}{int(item['month']):02d}")
            version = item["version"]
            if item.get("current") is not True or type(version) is not int or version < 1:
                raise ValueError(f"OPM returned an invalid current version for {family}/{month}")
            slot = releases.setdefault(month, {})
            if family in slot:
                raise ValueError(f"OPM lists more than one current file for {family}/{month}")
            slot[family] = {
                "family": family,
                "report_month": month,
                "version": f"v{version}",
                "filename": f"{family}_{month}_v{version}.parquet",
                "catalog_filename": item["filename"],
                "published_at": item["publishDate"],
                "source_url": f"{API}/{family}/{month[:4]}/{month[4:]}/{version}/download",
            }
    return releases


def plan_releases(releases, registered, through=None):
    if not registered:
        raise ValueError("Load the project baseline before discovering additional months")
    first_month = min(registered)
    plan = []
    for month in sorted(registered.keys() | releases.keys()):
        if month < first_month or (through and month > through):
            continue
        current = releases.get(month, {})
        loaded = registered.get(month, {})
        revisions = [family for family in loaded if family in current
                     and loaded[family] != current[family]["version"]]
        if revisions:
            status = "VERSION_REVIEW"
        elif len(loaded) == len(FAMILIES):
            status = "LOADED"
        elif len(current.keys() | loaded.keys()) < len(FAMILIES):
            status = "AWAITING_FILES"
        else:
            status = "READY"
        plan.append({"month": month, "status": status, "loaded_versions": loaded,
                     "versions_for_review": revisions, "releases": current})
    return plan


def inspect_download(path, release, expected_columns):
    parquet = pq.ParquetFile(path)
    schema = parquet.schema_arrow
    names = set(schema.names)
    if names != expected_columns or len(schema) != len(names):
        raise ValueError(f"Schema drift in {release['filename']}: missing {sorted(expected_columns - names)}, "
                         f"extra {sorted(names - expected_columns)}")
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    signature = "|".join(f"{field.name}:{field.type}" for field in schema)
    manifest = {**release, "size_bytes": str(path.stat().st_size), "row_count": str(parquet.metadata.num_rows),
                "column_count": str(len(schema)), "schema_hash": hashlib.sha256(signature.encode()).hexdigest()[:16],
                "sha256": digest}
    # Reuse the main loader's type, identity and metadata checks before opening a data transaction.
    parquet = verify_file(path, manifest)
    if parquet.metadata.num_rows == 0:
        raise ValueError(f"Empty release: {release['filename']}")
    is_snapshot = release["family"] == "employment"
    time_field = "snapshot_yyyymm" if is_snapshot else "personnel_action_effective_date_yyyymm"
    missing_time = different_month = 0
    for batch in parquet.iter_batches(columns=["count", time_field]):
        if pc.any(pc.not_equal(pc.fill_null(batch.column(0), ""), "1")).as_py():
            raise ValueError(f"Invalid count in {release['filename']}")
        time = pc.fill_null(batch.column(1), "")
        empty = pc.equal(time, "")
        malformed = pc.or_(pc.invert(pc.match_substring_regex(time, MONTH_PATTERN)), pc.starts_with(time, "0000"))
        if pc.any(pc.and_(pc.invert(empty), malformed)).as_py():
            raise ValueError(f"Invalid month in {release['filename']}")
        missing_time += pc.sum(empty).as_py()
        different_month += pc.sum(pc.and_(pc.invert(empty), pc.not_equal(time, release["report_month"]))).as_py()
    if is_snapshot and (missing_time or different_month):
        raise ValueError(f"Employment snapshot disagrees with the release period: {release['filename']}")
    return {**manifest, "missing_business_month": missing_time, "other_business_month": different_month}


def prepare_releases(conn, args, current, loaded, receipt):
    args.raw_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".opm-", dir=args.raw_dir) as temporary:
        prepared = []
        for family in FAMILIES:
            if family in loaded:
                continue
            release = current[family]
            expected = {name for name, in conn.execute(
                "SELECT column_name FROM information_schema.columns "
                "WHERE table_schema='staging' AND table_name=%s AND data_type='text'", (f"{family}_record",)
            )}
            path = Path(temporary) / release["filename"]
            with open_opm(release["source_url"]) as response, path.open("wb") as stream:
                shutil.copyfileobj(response, stream, length=1024 * 1024)
            item = inspect_download(path, release, expected)
            receipt["files"].append(item)
            prepared.append((path, item))
            print(f"PASS preflight {item['filename']} rows={item['row_count']} sha256={item['sha256']}", flush=True)
        for path, item in prepared:
            target = args.raw_dir / item["filename"]
            try:
                os.link(path, target)
            except FileExistsError:
                verify_file(target, item)


def apply_release(conn, args, candidate, receipt):
    month = candidate["month"]
    receipt["applied_month"] = month
    prepare_releases(conn, args, candidate["releases"], candidate["loaded_versions"], receipt)
    with conn.transaction():
        for item in receipt["files"]:
            source_load(conn, args, item, receipt["code_version"])
        metrics = build_model(conn, month, derive_release_labels=True)
        for family, key in zip(FAMILIES, ("headcount", "accessions", "separations"), strict=True):
            if metrics["marts"][key] != metrics["facts"][family]["rows"]:
                raise ValueError(f"Fact and Mart totals disagree for {family}/{month}")
        receipt["model"] = metrics
    print(f"PASS committed {month} to Fact and Mart: {metrics['marts']}", flush=True)


def run(args, receipt):
    releases = catalog()
    with connect(args) as conn:
        # Use the same orchestration lock as G3 to avoid racing a manual baseline run.
        conn.execute("SELECT pg_advisory_lock(hashtext('tv3/g3-pipeline'))")
        registered = {}
        for month, family, version, status, is_active in conn.execute(
            "SELECT report_month, family, version, status, is_active FROM raw_meta.source_file"
        ):
            if status != "LOADED" or not is_active:
                raise ValueError(f"Resolve existing source state for {family}/{month} before updating")
            registered.setdefault(month, {})[family] = version
        plan = plan_releases(releases, registered, args.through)
        receipt["plan"] = plan
        for period in plan:
            published = ", ".join(f"{family}={entry['version']}" for family, entry in period["releases"].items())
            print(f"{period['month']} {period['status']} {published}", flush=True)
        candidate = next((period for period in plan if period["status"] == "READY"), None)
        if not candidate:
            return "NO_NEW_MONTH"
        if not args.apply:
            return "DISCOVERED"
        apply_release(conn, args, candidate, receipt)
    return "APPLIED"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=ROOT / "configs/.env")
    parser.add_argument("--database")
    parser.add_argument("--raw-dir", type=Path, default=ROOT / "data/raw/opm_releases")
    parser.add_argument("--report-dir", type=Path, default=ROOT / "reports/opm_update")
    parser.add_argument("--through", type=validate_month, help="include releases up to this YYYYMM")
    parser.add_argument("--apply", action="store_true", help="import one complete missing month")
    parser.add_argument("--batch-size", type=int, default=10_000)
    args = parser.parse_args()
    if not args.config.is_file() or args.batch_size < 1:
        parser.error("provide a configuration file and a positive batch size")
    resolve_config(args)
    args.report_dir.mkdir(parents=True, exist_ok=True)
    started = datetime.now(UTC)
    path = args.report_dir / f"opm-{started:%Y%m%dT%H%M%S}-{uuid4().hex[:8]}.json"
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    receipt = {"started_at": started.isoformat(), "code_version": commit, "catalog": API,
               "mode": "apply" if args.apply else "discover", "through": args.through, "files": [],
               "loader_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    try:
        receipt["status"] = run(args, receipt)
    except Exception as error:
        receipt.update(status="FAILED", error=safe_error(error))
        print(f"FAIL {receipt['error']}", flush=True)
    finally:
        receipt["finished_at"] = datetime.now(UTC).isoformat()
        pending = path.with_suffix(".tmp")
        pending.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        pending.replace(path)
        print(f"{receipt['status']} receipt={path}", flush=True)
    return int(receipt["status"] == "FAILED")


if __name__ == "__main__":
    raise SystemExit(main())
