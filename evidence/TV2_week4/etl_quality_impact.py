"""Add measured KPI impact to the PostgreSQL ETL before/after evidence."""

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEEK3 = ROOT / "reports/week3"
OUTPUT = ROOT / "reports/TV2_l2_13_etl_quality_impact.csv"
RULES = {
    "DQ01": "Kiểm và chuyển count sang BIGINT, giữ giá trị gốc",
    "DQ02": "Phân loại NULL, rỗng, REDACTED và INVALID trước khi chuyển lương",
    "DQ03": "Tra Agency theo mã và kỳ, đưa dòng thiếu khóa dùng được vào Unknown",
    "DQ04": "Giữ tháng báo cáo và tháng nghiệp vụ ở các trường riêng",
}


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def index(rows, *fields):
    result = {tuple(row[field] for field in fields): row for row in rows}
    if len(result) != len(rows):
        raise ValueError(f"Duplicate ETL rows for {fields}")
    return result


def impact(row, quality):
    n = int(quality["rows"])
    invalid_count, unknown, other_month = (int(quality[k]) for k in (
        "count_not_one", "unknown_agency_rows", "other_month",
    ))
    pay_missing = sum(int(quality[k]) for k in ("pay_null", "pay_empty", "pay_redacted"))
    pay_invalid = int(row["pay_invalid"])
    family = row["family"]
    kpi = {"employment": "K01", "accessions": "K06", "separations": "K07"}[family]
    return {
        "DQ01": (n - invalid_count, f"{kpi}: {n} dòng có count = 1. Tổng trọng số bằng số dòng."),
        "DQ02": (pay_missing, f"EDA lương dùng {n - pay_missing - pay_invalid}/{n} giá trị số. "
                 f"Cả {n} dòng vẫn nằm trong tổng {kpi}."),
        "DQ03": (unknown, f"{kpi} theo Agency: {unknown} dòng trong nhóm Unknown, "
                 f"tổng theo kỳ giữ {n} dòng. K10 dùng độ phủ tham chiếu chính thức riêng."),
        "DQ04": (other_month, f"{kpi} theo kỳ báo cáo giữ {n} dòng. "
                 f"{other_month} dòng có tháng nghiệp vụ khác kỳ file."),
    }[row["rule"]]


def reconcile():
    quality = index(read(WEEK3 / "09_source_quality.csv"), "file_id")
    counts = index(read(WEEK3 / "07_file_counts.csv"), "file_id")
    measured = index(read(WEEK3 / "07_before_after.csv"), "file_id", "rule")
    keys = {(file_id, rule) for (file_id,) in quality for rule in RULES}
    if set(quality) != set(counts) or set(measured) != keys:
        raise ValueError("ETL reports do not cover the same files and rules")

    result = []
    for (file_id, rule), row in measured.items():
        q = quality[file_id,]
        file = counts[file_id,]
        identity = ("family", "report_month")
        if any(not row[k] == q[k] == file[k] for k in identity):
            raise ValueError(f"ETL identity mismatch for file {file_id}")
        n, before, after = int(q["rows"]), int(row["before_rows"]), int(row["after_rows"])
        if not n == before == after == int(file["ods"]) == int(file["dw"]):
            raise ValueError(f"ETL row count mismatch for file {file_id}")
        if any(row[k] != q[k] for k in ("pay_null", "pay_empty", "pay_redacted")) or row["invalid_count"] != q["count_not_one"]:
            raise ValueError(f"ETL quality count mismatch for file {file_id}")
        expected, description = impact(row, q)
        if int(row["affected_rows"]) != expected:
            raise ValueError(f"ETL affected count mismatch for {file_id}/{rule}")
        result.append({
            "file_id": file_id, "family": row["family"], "report_month": row["report_month"],
            "source_file": file["filename"], "rule_id": rule, "before": row["before"],
            "rule": RULES[rule], "after": row["after"], "affected_rows": expected,
            "before_rows": before, "after_rows": after, "kpi_impact": description,
            "pay_null": int(row["pay_null"]), "pay_empty": int(row["pay_empty"]),
            "pay_redacted": int(row["pay_redacted"]), "pay_invalid": int(row["pay_invalid"]),
        })
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    rows = reconcile()
    with args.output.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Verified {len(rows)} ETL rule/file combinations")


if __name__ == "__main__":
    main()
