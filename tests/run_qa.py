"""Run selected G2 regression scripts and retain a separate report for every run.

PASS covers the selected scripts with synthetic fixtures only, not real-data
ETL, the full Q01-Q15 plan, Power BI, SQL-DAX or public publication.
"""
import argparse
import csv
from datetime import datetime
import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
CHECKS = {
    "source": "tests/g2_source_checks.py",
    "model": "tests/g2_model_checks.py",
    "replay": "tests/g2_replay_checks.py",
}
SCOPE = "G2_REGRESSION_FIXTURES"
FIELDS = (
    "check", "script", "scope", "expected_exit_code", "actual_exit_code",
    "status", "duration_seconds", "log_file", "detail",
)


def resolve_from_root(path):
    return (ROOT / path).resolve() if not path.is_absolute() else path.resolve()


def missing_dependencies():
    return [name for name in ("psycopg", "pyarrow", "dotenv")
            if importlib.util.find_spec(name) is None]


def save_summary(directory, rows):
    temporary = directory / "qa_summary.csv.tmp"
    with temporary.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(directory / "qa_summary.csv")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path("configs/.env.qa.local"),
                        help="Local QA connection file; relative to the repository root")
    parser.add_argument("--output-root", type=Path, default=Path(".qa"),
                        help="Parent of unique run directories; relative to the repository root")
    parser.add_argument("--checks", nargs="+", choices=CHECKS, default=list(CHECKS),
                        help="Selected regression groups (default: source model replay)")
    args = parser.parse_args(argv)
    config = resolve_from_root(args.config)
    output = resolve_from_root(args.output_root)
    output.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().astimezone().strftime("%Y%m%d_%H%M%S_%f")
    directory = Path(tempfile.mkdtemp(prefix=f"TV5_Run_{stamp}_", dir=output))
    selected = list(dict.fromkeys(args.checks))
    rows = [dict(check=name, script=CHECKS[name], scope=SCOPE,
                 expected_exit_code=0, actual_exit_code="", status="NOT_RUN",
                 duration_seconds="", log_file="", detail="Not executed")
            for name in selected]
    save_summary(directory, rows)
    print(f"Scope: {SCOPE}; selected groups: {', '.join(selected)}", flush=True)
    print(f"Reports: {directory}", flush=True)

    problems = []
    if not config.is_file():
        problems.append("QA config file is missing; create it locally or pass --config")
    if sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE", "") not in ("", "0"):
        problems.append("Optimized Python disables assertions; remove -O/-OO/PYTHONOPTIMIZE")
    missing = missing_dependencies()
    if missing:
        problems.append("Missing dependencies: " + ", ".join(missing) + "; install requirements.txt")
    for row in rows:
        if not (ROOT / row["script"]).is_file():
            problems.append("Selected script is missing: " + row["script"])
    if problems:
        message = "; ".join(problems)
        for row in rows:
            row["detail"] = "Preflight failed: " + message
        save_summary(directory, rows)
        print("NOT_RUN: " + message, file=sys.stderr, flush=True)
        return 2

    interrupted = False
    for row in rows:
        row.update(status="RUNNING", log_file=f"{row['check']}.log", detail="Execution started")
        save_summary(directory, rows)
        print(f"Running {row['script']} ...", flush=True)
        started = time.perf_counter()
        try:
            with (directory / row["log_file"]).open("w", encoding="utf-8") as log:
                result = subprocess.run(
                    [sys.executable, str(ROOT / row["script"]), "--config", str(config)],
                    cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, check=False,
                )
            row.update(actual_exit_code=result.returncode,
                       status="PASS" if result.returncode == 0 else "FAIL",
                       detail="Child exit code matched expected 0" if result.returncode == 0
                       else "Child exited nonzero; inspect log for test or environment failure")
        except OSError as error:
            row.update(status="ERROR", detail=f"Could not launch script: {error}")
        except KeyboardInterrupt:
            row.update(status="INTERRUPTED", detail="Interrupted; not accepted as PASS")
            interrupted = True
        finally:
            row["duration_seconds"] = round(time.perf_counter() - started, 3)
            save_summary(directory, rows)
        print(f"  {row['check']}: {row['status']}", flush=True)
        if interrupted:
            for pending in rows:
                if pending["status"] == "NOT_RUN":
                    pending["detail"] = "Not executed after interruption"
            save_summary(directory, rows)
            break

    passed = sum(row["status"] == "PASS" for row in rows)
    print(f"{passed}/{len(rows)} selected regression groups PASS; scope: {SCOPE}", flush=True)
    print(f"Summary: {directory / 'qa_summary.csv'}", flush=True)
    if interrupted:
        return 130
    return 0 if passed == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
