"""Build Power BI DAX Query View batches and collect copied results as TV3 actuals."""
import argparse
import csv
from collections import Counter
import hashlib
import json
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

from prepare_demo import DUMP, REFERENCE, ROOT, verify_payload

sys.path.insert(0, str(ROOT / "evidence/TV3_week4"))
from sql_dax_checks import reconcile
OUTPUT_FIELDS = ["case_id", "dax_value", "dax_is_blank", "value_unit", "display_decimals",
                 "operator", "report_version", "data_version", "evidence"]
MEASURES = {
    "K01": "K01 Headcount",
    "K02": "K02 Change",
    "K03": "K03 MoM %",
    "K04": "K04 Agency Share",
    "K06": "K06 Accessions",
    "K07": "K07 Separations",
    "K08": "K08 Event Difference",
    "K10": "K10 Official Coverage",
}
BATCHES = {"D1_D3": "D1_D3_176.dax", "K10": "K10_104_model_only.dax"}


def records(path, **options):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, **options))


def batch_cases(path, batch):
    cases = [
        row for row in records(path)
        if (row["kpi"] == "K10" if batch == "K10" else row["kpi"] in MEASURES and row["kpi"] != "K10")
    ]
    if len(cases) != len({row["case_id"] for row in cases}) or not cases:
        raise ValueError("Ambiguous or empty SQL test cases in this batch")
    return cases


def dax_text(value):
    return '"' + value.replace('"', '""') + '"'


def treatas(column, value):
    literal = value if isinstance(value, int) else dax_text(value)
    return "TREATAS ( { " + str(literal) + " }, " + column + " )"


def case_expression(row):
    fields = json.loads(row["filter_json"])
    kpi = row["kpi"]
    args = [treatas("'dim_month'[month_key]", fields["month"])]
    if "agency_code" in fields:
        args.append(treatas("'dim_agency'[agency_code]", fields["agency_code"]))
    measure = MEASURES[kpi]
    if "lookup_field" in fields:
        if kpi != "K10":
            raise ValueError(f"Unexpected lookup filter for {kpi}")
        args.append(treatas("'dq_coverage_monthly'[family]", fields["family"]))
        args.append(treatas("'dq_coverage_monthly'[lookup_field]", fields["lookup_field"]))
    if "category_code" in fields:
        if kpi not in {"K06", "K07"}:
            raise ValueError(f"Unexpected category filter for {kpi}")
        args.append(treatas("'dim_action_category'[family]", fields["family"]))
        args.append(treatas("'dim_action_category'[category_code]", fields["category_code"]))
        measure = "K06+K07 Events"
    if set(fields) - {"month", "agency", "agency_code", "family", "lookup_field", "category_code"}:
        raise ValueError("Unsupported filter in " + row["case_id"])
    call = "CALCULATE ( [" + measure + "], " + ", ".join(args) + " )"
    return (
        f"        VAR Observed = {call}\n"
        "        RETURN ROW ( "
        f'"case_id", {dax_text(row["case_id"])}, '
        '"dax_value", IF ( ISBLANK ( Observed ), "", FORMAT ( Observed, "0.############", "en-US" ) ), '
        '"dax_is_blank", IF ( ISBLANK ( Observed ), "true", "false" ) )'
    )


def batch_query(cases):
    names = [f"Case{i:03d}" for i in range(1, len(cases) + 1)]
    blocks = [f"    VAR {name} =\n{case_expression(row)}" for name, row in zip(names, cases)]
    return ("// Run in Power BI Desktop DAX Query View. This query reads existing measures.\n"
            "// SQL expected values are deliberately not included.\n"
            "DEFINE\n" + "\n".join(blocks) + "\nEVALUATE\n    UNION ( "
            + ",\n        ".join(", ".join(names[i:i+8]) for i in range(0, len(names), 8))
            + " )\nORDER BY [case_id]\n")


def copied_grid(path):
    result = {}
    for row in records(path, delimiter="\t"):
        normalized = {key.strip().strip("[]").lower(): (value or "").strip()
                      for key, value in row.items() if key is not None}
        if set(normalized) != {"case_id", "dax_value", "dax_is_blank"}:
            raise ValueError("Use the Copy button on the DAX results grid and save as a UTF-8 TSV")
        key = normalized["case_id"]
        if not key or key in result:
            raise ValueError(f"Duplicate or empty ID in copied result: {key}")
        result[key] = normalized
    return result


def dump_checksum(path):
    checksum = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            checksum.update(block)
    return checksum.hexdigest()


def import_rows(cases, grid, operator, report, dump, evidence):
    expected = {row["case_id"] for row in cases}
    if expected != set(grid):
        raise ValueError(f"Grid differs from case set: missing {len(expected-set(grid))}, unexpected {len(set(grid)-expected)}")
    version = "G3:" + dump_checksum(dump)
    if {row["data_version"] for row in cases} != {version}:
        raise ValueError("The loaded dump's SHA-256 must match the SQL reference")
    if not operator.strip() or not evidence.strip() or not re.fullmatch(r"[a-f0-9]{40}", report):
        raise ValueError("Name the operator, evidence path and exact 40-character report commit")
    for case in cases:
        observed = grid[case["case_id"]]
        blank = observed["dax_is_blank"].lower()
        value = observed["dax_value"]
        if blank == "true":
            if value:
                raise ValueError(f"BLANK cell contains a value: {case['case_id']}")
        elif blank == "false":
            try:
                number = Decimal(value)
            except InvalidOperation as error:
                raise ValueError(f"Numeric cell missing or malformed: {case['case_id']}") from error
            if not number.is_finite() or not re.fullmatch(r"-?[0-9]+(?:\.[0-9]{0,12})?", value):
                raise ValueError(f"Unexpected number from DAX query: {case['case_id']}")
        else:
            raise ValueError(f"Use explicit true or false for {case['case_id']}")
        yield dict(case_id=case["case_id"], dax_value=value, dax_is_blank=blank, value_unit=case["value_unit"],
                   display_decimals=12, operator=operator.strip(), report_version=report,
                   data_version=version,evidence=evidence.strip())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, default=REFERENCE)
    sub = parser.add_subparsers(dest="command", required=True)
    generator = sub.add_parser("build")
    generator.add_argument("--output-dir", type=Path, required=True)
    collect = sub.add_parser("collect")
    collect.add_argument("--batch", choices=BATCHES, required=True)
    collect.add_argument("--grid", type=Path, required=True)
    collect.add_argument("--dump", type=Path, default=DUMP)
    collect.add_argument("--operator", required=True)
    collect.add_argument("--evidence", required=True)
    collect.add_argument("--output", type=Path, required=True)
    comparison = sub.add_parser("compare")
    comparison.add_argument("--batch", choices=BATCHES, required=True)
    comparison.add_argument("--actuals", type=Path, required=True)
    comparison.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.command == "build":
        args.output_dir.mkdir(parents=True, exist_ok=True)
        for batch, name in BATCHES.items():
            cases = batch_cases(args.reference, batch)
            (args.output_dir / name).write_text(batch_query(cases), encoding="utf-8")
            print(f"{name}: {len(cases)} cases")
        return

    _, report_version = verify_payload()
    cases = batch_cases(args.reference, args.batch)
    if args.command == "compare":
        compared = reconcile(cases, records(args.actuals), report_version)
        with args.output.open("x", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(compared[0]))
            writer.writeheader()
            writer.writerows(compared)
        counts = Counter(row["status"] for row in compared)
        print(f"PBIP {report_version} · {dict(counts)}")
        return int(counts != {"PASS": len(cases)})

    grid = copied_grid(args.grid)
    actuals = list(import_rows(cases, grid, args.operator, report_version, args.dump, args.evidence))
    with args.output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(actuals)
    print(f"{args.output}: {len(actuals)} rows for the TV3 importer")


if __name__ == "__main__":
    sys.exit(main())
