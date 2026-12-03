"""Reproduce the TV2 L2-18 EDA and check K01 against the published Mart."""

import argparse
import csv
import hashlib
import json
from collections import Counter
from itertools import product
from math import fsum, isclose, sqrt
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT = "202504"
AGENCY = "AF"
OTHER = "(Other)"
MISSING = (None, "", "REDACTED")


def read_rows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def only_row(rows, **keys):
    matches = [row for row in rows if all(row[key] == value for key, value in keys.items())]
    if len(matches) != 1:
        raise ValueError(f"Expected one evidence row for {keys}, found {len(matches)}")
    return matches[0]


def head_groups(totals):
    return sorted(totals, key=lambda code: (-totals[code], code))[:10]


def group_totals(counts):
    by_agency = Counter()
    by_series = Counter()
    for (agency, series), count in counts.items():
        by_agency[agency] += count
        by_series[series] += count
    return by_agency, by_series


def check_crosstab(source_counts):
    eligible = {(a, s): count for (a, s), count in source_counts.items()
                if a not in MISSING and s not in MISSING}
    agency_totals, series_totals = group_totals(eligible)
    top_agency, top_series = head_groups(agency_totals), head_groups(series_totals)
    counts = Counter()
    for (agency, series), count in eligible.items():
        counts[agency if agency in top_agency else OTHER, series if series in top_series else OTHER] += count

    agency_totals, series_totals = group_totals(counts)
    n = sum(counts.values())
    dimensions = (len(agency_totals), len(series_totals))
    published = read_rows("reports/05_crosstab_agency_occupation.csv")
    cell_keys = {(row["row"], row["column"]) for row in published}
    if cell_keys != set(product(agency_totals, series_totals)) or len(cell_keys) != len(published):
        raise ValueError("Published crosstab has missing, extra or duplicate cells")

    contributions = []
    low_expected = 0
    for row in published:
        agency, series = row["row"], row["column"]
        observed = counts[agency, series]
        row_total, col_total = agency_totals[agency], series_totals[series]
        expected = row_total * col_total / n
        contribution = (observed - expected) ** 2 / expected
        if (observed, row_total, col_total) != tuple(int(row[k]) for k in (
            "observed", "row_total", "column_total",
        )) or not all(isclose(value, float(row[key]), rel_tol=0, abs_tol=1e-8) for value, key in (
            (expected, "expected"), (contribution, "chi_square_component"),
        )):
            raise ValueError(f"Crosstab differs at {agency}/{series}")
        contributions.append(contribution)
        low_expected += expected < 5
    chi_square = fsum(contributions)
    row_df, col_df = (size - 1 for size in dimensions)
    cramer_v = sqrt(chi_square / (n * min(row_df, col_df)))
    if (dimensions, round(cramer_v, 6)) != ((11, 11), 0.247801):
        raise ValueError("Unexpected snapshot crosstab dimensions or Cramér’s V")
    return {
        "eligible": n,
        "excluded": sum(source_counts.values()) - n,
        "cells_matched": len(published),
        "expected_below_five": low_expected,
        "chi_square": round(chi_square, 6),
        "df": row_df * col_df,
        "cramer_v": round(cramer_v, 6),
    }


def check_k01(source_af):
    mart = only_row(read_rows("reports/week3/05_kpi_agency.csv"), month_key=SNAPSHOT, agency_code=AGENCY)
    crosscheck = only_row(read_rows("reports/TV2_l2_14_source_mart.csv"),
                          report_month=SNAPSHOT, period_role="snapshot", kpi="K01", agency_scope=AGENCY)
    # Figure read from the pinned Power BI screenshot described in the L2-18 report.
    power_bi_screenshot = 170447
    mart_af = int(mart["headcount"])
    crosscheck_values = tuple(int(crosscheck[k]) for k in ("source_value", "mart_value", "mart_minus_source"))
    if not source_af == mart_af == power_bi_screenshot or crosscheck_values != (
        source_af, mart_af, 0,
    ) or crosscheck["status"] != "PASS":
        raise ValueError("K01 differs between the raw snapshot and published evidence")
    return {"snapshot": SNAPSHOT, "agency": AGENCY, "parquet": source_af, "mart_export": mart_af,
            "power_bi_screenshot": power_bi_screenshot, "difference": source_af - mart_af}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parquet", type=Path, help="Locked Employment 202504 v4 Parquet")
    args = parser.parse_args()

    baseline = only_row(read_rows("docs/03_source_inventory.csv"), family="employment", report_month=SNAPSHOT,
                        version="v4")
    with args.parquet.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if digest != baseline["sha256"]:
        raise ValueError("Input checksum does not match the locked Employment snapshot")

    with duckdb.connect() as con:
        groups = con.execute('''
            SELECT agency_code, occupational_series_code, count(*) AS n
            FROM read_parquet(?)
            WHERE snapshot_yyyymm = ?
            GROUP BY agency_code, occupational_series_code
        ''', [str(args.parquet), SNAPSHOT]).fetchall()
        source_counts = {(a, s): n for a, s, n in groups}
        total, count_violations, source_af = con.execute('''
            SELECT count(*),
                   count(*) FILTER (WHERE "count" IS DISTINCT FROM '1'
                                      OR snapshot_yyyymm IS DISTINCT FROM ?),
                   sum(try_cast("count" AS BIGINT))
                       FILTER (WHERE agency_code = ? AND snapshot_yyyymm = ?)
            FROM read_parquet(?)
        ''', [SNAPSHOT, AGENCY, SNAPSHOT, str(args.parquet)]).fetchone()
    if count_violations or not total == int(baseline["row_count"]) == sum(source_counts.values()):
        raise ValueError("Source snapshot or count invariant failed")

    print(json.dumps({"input_sha256": digest, "rows": total, "eda": check_crosstab(source_counts),
                      "k01": check_k01(source_af)}, indent=2))


if __name__ == "__main__":
    main()
