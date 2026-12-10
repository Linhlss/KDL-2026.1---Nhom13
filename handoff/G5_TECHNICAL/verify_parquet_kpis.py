"""Recompute delivered BI reference values from the 12 original Parquet files."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from time import perf_counter

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

CATEGORY_COLUMNS = {"accessions": "accession_category_code", "separations": "separation_category_code"}


def csv_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def sha256(path):
    with path.open("rb") as file:
        digest = hashlib.sha256()
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)
        return digest.hexdigest()


def tally_source(raw, inventory):
    workforce = Counter()
    events = Counter()
    event_categories = Counter()
    sources = []
    for item in csv_rows(inventory):
        family = item["family"]
        report_month = int(item["report_month"])
        file = raw / item["filename"]
        if not file.is_file():
            file = raw / family / item["filename"]
        if file.stat().st_size != int(item["size_bytes"]) or sha256(file) != item["sha256"]:
            raise ValueError("Size or SHA-256 mismatch: " + file.name)
        parquet = pq.ParquetFile(file)
        if parquet.metadata.num_rows != int(item["row_count"]) or len(parquet.schema_arrow) != int(item["column_count"]):
            raise ValueError("Row or column count mismatch: " + file.name)

        category = CATEGORY_COLUMNS.get(family)
        recorded_month = "personnel_action_effective_date_yyyymm" if category else "snapshot_yyyymm"
        columns = [recorded_month, "agency_code", "count", "annualized_adjusted_basic_pay"]
        if category:
            columns.append(category)
        read_rows = 0
        timing = perf_counter()
        non_report_month = 0
        pay_redacted = 0
        pay_nulls = 0
        for batch in parquet.iter_batches(columns=columns, batch_size=131072, use_threads=True):
            recorded, agency, count, pay = [pc.utf8_trim_whitespace(batch.column(i)) for i in range(4)]
            if not pc.all(pc.fill_null(pc.equal(count, "1"), False)).as_py():
                raise ValueError("Parquet contains a non-unit count: " + file.name)
            if not pc.all(pc.fill_null(pc.match_substring_regex(agency, r"^[A-Z0-9]+$"), False)).as_py():
                raise ValueError("Unexpected agency code; review normalization: " + file.name)
            if not pc.all(pc.fill_null(pc.match_substring_regex(recorded, r"^[0-9]{6}$"), False)).as_py():
                raise ValueError("Unexpected business month: " + file.name)
            pay_nulls += pay.null_count
            pay_redacted += pc.sum(pc.fill_null(pc.equal(pc.utf8_upper(pay), "REDACTED"), False)).as_py()
            non_report_month += pc.sum(pc.not_equal(recorded, str(report_month))).as_py()
            if category:
                action = pc.utf8_trim_whitespace(batch.column(4))
                if not pc.all(pc.fill_null(pc.match_substring_regex(action, r"^[A-Z0-9]+$"), False)).as_py():
                    raise ValueError("Unexpected action category: " + file.name)
                tally = pa.table({"agency": agency, "category": action, "n": pc.cast(count, pa.int64())})
                for row in tally.group_by(["agency", "category"]).aggregate([("n", "sum")]).to_pylist():
                    event_categories[report_month, family, row["agency"], row["category"]] += row["n_sum"]
                    events[report_month, family, row["agency"]] += row["n_sum"]
            else:
                tally = pa.table({"agency": agency, "snapshot": recorded, "n": pc.cast(count, pa.int64())})
                for row in tally.group_by(["snapshot", "agency"]).aggregate([("n", "sum")]).to_pylist():
                    workforce[int(row["snapshot"]), row["agency"]] += row["n_sum"]
            read_rows += batch.num_rows
        if read_rows != parquet.metadata.num_rows:
            raise ValueError("Scanner row count differs from the footer: " + file.name)
        sources.append({
            "filename": file.name, "family": family, "report_month": report_month,
            "bytes": file.stat().st_size, "sha256": item["sha256"],
            "rows": read_rows, "non_report_business_month": non_report_month,
            "pay_null": pay_nulls, "pay_redacted": pay_redacted, "scan_seconds": round(perf_counter()-timing, 3),
        })
        print(f"{file.name}: {read_rows:,} rows, SHA-256 and count verified", flush=True)
    if len(sources) != 12 or len({(r["family"], r["report_month"]) for r in sources}) != 12:
        raise ValueError("Expected exactly 3 source families across four distinct months")
    return workforce, events, event_categories, sources


def calendar_previous(month):
    if month % 100 == 1:
        return (month // 100 - 1) * 100 + 12
    return month - 1


def ratio(numerator, denominator):
    if numerator is None or not denominator:
        return None
    return (Decimal(numerator) / Decimal(denominator)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)


def compare(numerics, reference_cases):
    workforce, events, categories, _ = numerics
    totals = Counter()
    total_events = Counter()
    total_categories = Counter()
    for (month, _), count in workforce.items():
        totals[month] += count
    for (month, family, _), count in events.items():
        total_events[month, family] += count
    for (month, family, _, category), count in categories.items():
        total_categories[month, family, category] += count

    def value(kpi, filters):
        month = filters["month"]
        agency = filters.get("agency_code")
        if kpi in {"K01", "K02", "K03", "K04"}:
            key = (month, agency) if agency else month
            series = workforce if agency else totals
            current = series.get(key)
            if kpi == "K01":
                return current
            if kpi == "K04":
                return ratio(current, totals[month])
            previous_month = calendar_previous(month)
            previous = series.get((previous_month, agency) if agency else previous_month)
            difference = current - previous if current is not None and previous is not None else None
            return difference if kpi == "K02" else ratio(difference, previous)
        if "category_code" in filters:
            family = filters["family"]
            category = filters["category_code"]
            return categories.get((month, family, agency, category)) if agency else total_categories.get((month, family, category))
        if agency:
            # An agency missing both families has no row in the shipped flows Mart.
            if not any((month, family, agency) in events for family in CATEGORY_COLUMNS):
                return None
            accessions, separations = [events[month, family, agency] for family in CATEGORY_COLUMNS]
        else:
            accessions, separations = [total_events[month, family] for family in CATEGORY_COLUMNS]
        return {"K06": accessions, "K07": separations, "K08": accessions-separations}[kpi]

    out = []
    for row in csv_rows(reference_cases):
        if row["kpi"] in {"K10", "UNKNOWN"}:
            continue
        observed = value(row["kpi"], json.loads(row["filter_json"]))
        expected = Decimal(row["sql_value"]) if row["sql_is_blank"] == "false" else None
        out.append({
            "case_id": row["case_id"], "kpi": row["kpi"], "filters": row["filter_json"],
            "sql_value": row["sql_value"], "parquet_value": "" if observed is None else str(observed),
            "comparison": "PASS" if observed == expected else "FAIL",
        })
    if len(out) != 176 or len({r["case_id"] for r in out}) != len(out):
        raise ValueError("This review expects the 176 distinct visible KPI cases of PR #72")
    return out


def exact_delivered_groups(numerics, sql_dir):
    workforce, events, categories, _ = numerics

    def keyed(name, key, units):
        rows = csv_rows(sql_dir / name)
        index = {key(r): units(r) for r in rows}
        if len(index) != len(rows):
            raise ValueError("Duplicate SQL group in " + name)
        return index

    sql_workforce = keyed("K01_K02_K03_AGENCY.csv",
                          lambda r: (int(r["month_key"]), r["agency_code"]),
                          lambda r: int(r["k01"]))
    sql_flows = keyed("K06_K07_K08_AGENCY.csv",
                      lambda r: (int(r["month_key"]), r["agency_code"]),
                      lambda r: (int(r["k06"]), int(r["k07"])))
    sql_categories = keyed("K06_K07_CATEGORY_AGENCY.csv",
                           lambda r: (int(r["month_key"]), r["family"], r["agency_code"], r["category_code"]),
                           lambda r: (int(r["events"]), int(r["source_rows"])))
    flows = {(month, agency): (events[month, "accessions", agency], events[month, "separations", agency])
             for month, _, agency in events}
    inputs = (
        ("snapshot_by_agency", workforce, sql_workforce),
        ("flows_by_agency", flows, sql_flows),
        ("flows_by_agency_category", {k: (v, v) for k, v in categories.items()}, sql_categories),
    )
    return {name: {"parquet_groups": len(raw), "sql_groups": len(shipped),
                   "differences": sum(raw.get(key) != shipped.get(key) for key in raw.keys() | shipped.keys())}
            for name, raw, shipped in inputs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", required=True, type=Path)
    parser.add_argument("--tv3", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    inventory = args.tv3 / "docs/03_source_inventory.csv"
    report = args.tv3 / "reports/week4/sql_dax_reference.csv"
    numerics = tally_source(args.raw, inventory)
    comparisons = compare(numerics, report)
    groups = exact_delivered_groups(numerics, args.tv3 / "reports/week4/sql_reference")
    sources = numerics[-1]
    result = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "operator": "Codex independent review",
        "sql_reference_pr": "https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/72",
        "sql_reference_commit": "398a98342eb4e52c7b20c2a15fba3d6919d19ad3",
        "inventory_sha256": sha256(inventory), "reference_sha256": sha256(report),
        "parquet_files": len(sources), "parquet_rows": sum(item["rows"] for item in sources),
        "event_effective_month_differs_from_report": sum(item["non_report_business_month"] for item in sources
                                                        if item["family"] != "employment"),
        "pay_redacted_rows": sum(item["pay_redacted"] for item in sources),
        "pay_null_rows": sum(item["pay_null"] for item in sources),
        "groups": groups,
        "case_status_counts": dict(Counter(row["comparison"] for row in comparisons)),
        "scope": "Direct Parquet to shipped SQL tables and visible KPI values. K10 official audit, technical Unknown keys, ETL replay, Power BI runtime and member sign-off are distinct.",
    }
    (args.output / "result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    for name, rows in (("raw_file_checks", sources), ("visible_kpi_checks", comparisons)):
        with (args.output / f"{name}.csv").open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    print(json.dumps({k: result[k] for k in ("parquet_files", "parquet_rows", "groups", "case_status_counts")}, indent=2))
    if any(value["differences"] for value in groups.values()) or any(row["comparison"] == "FAIL" for row in comparisons):
        raise SystemExit("Parquet and SQL comparisons differ")


if __name__ == "__main__":
    main()
