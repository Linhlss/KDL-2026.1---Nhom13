"""Check the 12-file warehouse in one read-only PostgreSQL snapshot."""
import argparse
from collections import Counter
from datetime import UTC, datetime
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "etl"))

from psycopg import sql
from g2_pipeline import connect, reconciliation, resolve_config, rows, write_csv
from g2_model import FACTS
from g3_pipeline import MONTHS
from g3_quality import export_quality

DIMENSIONS = {
    "report_month_key": ("dim_month", "month_key"),
    "agency_key": ("dim_agency", "agency_key"),
    "snapshot_month_key": ("dim_month", "month_key"),
    "effective_month_key": ("dim_month", "month_key"),
    "category_key": ("dim_action_category", "category_key"),
}


def check_fact_joins(conn, sources, output):
    results = []
    for family, fact in FACTS.items():
        keys = ["report_month_key", "agency_key"]
        keys.extend(["snapshot_month_key"] if family == "employment" else ["effective_month_key", "category_key"])
        for left in keys:
            target, right = DIMENSIONS[left]
            query = sql.SQL("""
                SELECT f.file_id, count(*), count(d.{right}),
                       count(*) FILTER (WHERE f.{left} IS NULL),
                       count(*) FILTER (WHERE f.{left} = 0)
                FROM dw.{fact} f LEFT JOIN dw.{target} d ON f.{left} = d.{right}
                GROUP BY f.file_id ORDER BY f.file_id
            """).format(fact=sql.Identifier(fact), target=sql.Identifier(target),
                        left=sql.Identifier(left), right=sql.Identifier(right))
            observed = {file_id: values for file_id, *values in conn.execute(query)}
            for file_id, (month, n) in sources[family].items():
                joined, matched, nulls, unknown = observed.pop(file_id, (0, 0, 0, 0))
                passed = joined == matched == n and nulls == 0
                results.append({
                    "relationship": f"dw.{fact}.{left} → dw.{target}.{right}",
                    "report_month": month, "rows_before": n, "rows_after_left_join": joined,
                    "rows_after_inner_join": matched, "null_keys": nulls, "unknown_keys": unknown,
                    "physical_join_result": "PASS" if passed else "FAIL",
                    "business_codebook": "DERIVED/PARTIAL" if target != "dim_month" else "CALENDAR",
                })
            if observed:
                raise ValueError(f"Unexpected source files in dw.{fact}")
    write_csv(output / "fact_join_cardinality.csv", results)
    if any(row["physical_join_result"] == "FAIL" for row in results):
        raise ValueError("Unexpected fact join cardinality")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--database", required=True)
    parser.add_argument("--raw-dir", type=Path, required=True)
    parser.add_argument("--operator", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not args.config.is_file():
        parser.error("PostgreSQL config is missing")
    args.report_dir = args.output.resolve()
    args.report_dir.mkdir(parents=True, exist_ok=False)
    resolve_config(args)

    inventory = ROOT / "docs/03_source_inventory.csv"
    selected = rows(inventory)
    expected = {(r["family"], r["report_month"]): (r["filename"], r["sha256"], int(r["row_count"])) for r in selected}
    if len(selected) != 12 or set(expected) != {(family, month) for family in FACTS for month in MONTHS}:
        raise ValueError("Expected one source per family/month for the four-month baseline")
    summary = {
        "operator": args.operator, "purpose": "READ_ONLY_FULL_BASELINE",
        "code_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "audit_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "inventory_sha256": hashlib.sha256(inventory.read_bytes()).hexdigest(),
        "started_at": datetime.now(UTC).isoformat(), "machine": platform.platform(),
        "database": args.database, "status": "RUNNING",
    }
    report = args.report_dir / "audit.json"
    def save():
        report.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    save()
    try:
        with connect(args) as conn, conn.transaction():
            conn.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
            summary["postgres"] = conn.execute("SELECT version()").fetchone()[0]
            actual = conn.execute("""
                SELECT file_id, family, report_month, filename, sha256, row_count FROM raw_meta.source_file
                WHERE is_active AND status = 'LOADED' ORDER BY family, report_month
            """).fetchall()
            if len(actual) != 12 or {(f, m): (name, sha, n) for _, f, m, name, sha, n in actual} != expected:
                raise ValueError("Active source identities differ from inventory")
            sources = {family: {} for family in FACTS}
            for file_id, family, month, _, _, count in actual:
                sources[family][file_id] = month, count
            summary.update(source_files=len(actual), source_rows=sum(row[-1] for row in actual))
            print("Verified registered source identities", flush=True)
            counts = [row for month in MONTHS for row in reconciliation(conn, month, args.report_dir / "monthly" / month)]
            write_csv(args.report_dir / "reconciliation.csv", counts)
            summary["reconciliation"] = dict(Counter(row["status"] for row in counts))
            print("Verified staging, ODS, Fact and Mart lineage", flush=True)
            export_quality(conn, args, selected)
            summary["quality_checks"] = dict(Counter(r["status"] for r in rows(args.report_dir / "09_quality_checks.csv")))
            check_fact_joins(conn, sources, args.report_dir)
            summary["fact_join_checks"] = dict(Counter(r["physical_join_result"] for r in rows(args.report_dir / "fact_join_cardinality.csv")))
            baseline = (ROOT / "sql/tests/08_g3_full_baseline.sql").read_text(encoding="utf-8")
            conn.execute("\n".join(line for line in baseline.splitlines() if not line.startswith("\\")))
        summary["status"] = "PASS"
    except Exception as error:
        summary.update(status="FAIL", error=f"{type(error).__name__}: {error}")
        raise
    finally:
        summary["finished_at"] = datetime.now(UTC).isoformat()
        save()
    print(json.dumps(summary, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
