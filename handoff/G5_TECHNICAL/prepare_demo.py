"""Check the release files and safely restore the PostgreSQL database used by PBIP."""
import argparse
from getpass import getpass
import hashlib
import json
import os
from pathlib import Path
import re
from secrets import token_hex
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DUMP = ROOT / "handoff/TV3_G3/workforce_g3.dump"
REPORT = "bi/powerbi/workforce_mvp_g3_d1"
MANIFEST = ROOT / "demo_manifest.json"
DB_BASELINE = HERE / "demo_database.json"
REFERENCE = ROOT / "reports/week4/sql_dax_reference.csv"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_payload():
    baseline = json.loads(DB_BASELINE.read_text(encoding="utf-8"))
    if sha256(DUMP) != baseline["dump_sha256"]:
        raise ValueError("Checksum của dump G3 không khớp.")
    if MANIFEST.is_file():
        version = json.loads(MANIFEST.read_text(encoding="utf-8"))
        for name, expected in version["files"].items():
            path = ROOT / name
            if not path.is_file() or not path.resolve().is_relative_to(ROOT) or sha256(path) != expected:
                raise ValueError(f"Tệp khác phiên bản đã ghim: {name}")
        released_report = {name for name in version["files"] if name.startswith(REPORT + "/")}
        report = ROOT / REPORT
        local_report = {p.relative_to(ROOT).as_posix() for p in report.rglob("*")
                        if p.is_file() and ".pbi" not in p.relative_to(report).parts}
        if released_report != local_report:
            raise ValueError("Danh sách tệp Power BI khác bản đã ghim. Dùng bản giải nén mới.")
        commit = version["commit"]
    else:
        if not (ROOT / ".git").exists():
            raise ValueError("Thiếu demo_manifest.json. Giải nén đủ gói kỹ thuật.")
        if subprocess.check_output(
            ["git", "status", "--porcelain", "--", REPORT, str(REFERENCE.relative_to(ROOT)), str(DB_BASELINE.relative_to(ROOT)), str(DUMP.relative_to(ROOT))],
            cwd=ROOT,
        ):
            raise ValueError("PBIP, dump hoặc bảng SQL trên thư mục Git đã thay đổi.")
        commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("Mã commit của gói kỹ thuật không hợp lệ.")
    return baseline, commit


def sql_output(command, env, database, query):
    return subprocess.check_output(
        [*command, "--dbname", database, "--command", query], env=env,
    ).decode("utf-8").strip()


def inspect_database(psql, env, database, baseline):
    table_sql = ",\n".join(
        f"'{table}', (SELECT json_build_object('rows', count(*), 'digest', "
        "encode(sha256(convert_to(coalesce(jsonb_agg(to_jsonb(t) "
        "ORDER BY to_jsonb(t)::text COLLATE \"C\")::text, '[]'), 'UTF8')), 'hex')) "
        f"FROM {table} t)"
        for table in baseline["database_tables"]
    )
    sql = f"""
SET default_transaction_read_only = on;
SET DateStyle = 'ISO, YMD';
SELECT json_build_object(
  'server_version', current_setting('server_version'),
  'tables', json_build_object({table_sql}),
  'columns', (SELECT json_object_agg(source, columns) FROM (
    SELECT table_schema || '.' || table_name AS source,
           json_object_agg(column_name, data_type) AS columns
    FROM information_schema.columns
    WHERE table_schema IN ('dw', 'mart')
    GROUP BY table_schema, table_name
  ) s),
  'relations', (SELECT json_agg(schemaname || '.' || tablename ORDER BY schemaname, tablename)
                FROM pg_tables WHERE schemaname NOT IN ('pg_catalog', 'information_schema'))
);
"""
    observed = json.loads(sql_output(psql, env, database, sql))
    bad = [table for table, wanted in baseline["database_tables"].items() if observed["tables"][table] != wanted]
    if bad or sorted(observed["relations"]) != sorted(baseline["database_tables"]):
        raise ValueError(f"Database {database} khác bản demo G3: " + (", ".join(bad) or "danh sách bảng"))
    if observed["columns"] != baseline["database_columns"]:
        raise ValueError(f"Database {database} có kiểu hoặc tên cột khác bản demo G3.")
    return observed


def restore_database(psql, conn, env, database, baseline):
    staging = f"nhom13_g5_restore_{token_hex(6)}"
    created = False
    try:
        sql_output(psql, env, "postgres", f'CREATE DATABASE "{staging}"')
        created = True
        subprocess.run(
            ["pg_restore", *conn, "--dbname", staging, "--no-owner", "--no-acl",
             "--single-transaction", "--exit-on-error", str(DUMP)], env=env, check=True,
        )
        observed = inspect_database(psql, env, staging, baseline)
        # Rename only a verified database. PostgreSQL refuses to replace an existing name.
        sql_output(psql, env, "postgres", f'ALTER DATABASE "{staging}" RENAME TO "{database}"')
        created = False
        return observed
    finally:
        if created:
            sql_output(psql, env, "postgres", f'DROP DATABASE "{staging}"')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--user", required=True, help="PostgreSQL role used to connect")
    parser.add_argument("--restore", action="store_true", help="Create the demo database if absent")
    parser.add_argument("--prompt-password", action="store_true", help="Enter the PostgreSQL password once")
    parser.add_argument("--output", type=Path, help="Save a JSON receipt without overwriting an existing file")
    args = parser.parse_args()
    baseline, commit = verify_payload()
    if args.output and (args.output.exists() or not args.output.parent.is_dir()):
        raise ValueError("Chọn một tệp kết quả mới trong thư mục đã có.")
    commands = ["psql", "pg_restore"] if args.restore else ["psql"]
    if missing := [command for command in commands if not shutil.which(command)]:
        raise ValueError("Thêm thư mục bin của PostgreSQL vào PATH để chạy: " + ", ".join(missing))
    host, port, database = (baseline["postgres"][key] for key in ("host", "port", "database"))
    if not re.fullmatch(r"[a-z][a-z0-9_]+", database):
        raise ValueError("Tên database trong baseline không hợp lệ.")
    env = {**os.environ, "PGCLIENTENCODING": "UTF8", "PGCONNECT_TIMEOUT": "5"}
    if args.prompt_password:
        env["PGPASSWORD"] = getpass("Mật khẩu PostgreSQL: ")
    conn = ["--host", host, "--port", str(port), "--username", args.user, "--no-password"]
    psql = ["psql", *conn, "-XqAt", "--set", "ON_ERROR_STOP=1"]
    exists = sql_output(psql, env, "postgres", f"SELECT 1 FROM pg_database WHERE datname = '{database}'")
    if exists:
        observed = inspect_database(psql, env, database, baseline)
        operation = "verified_existing"
    elif args.restore:
        observed = restore_database(psql, conn, env, database, baseline)
        operation = "restored_clean"
    else:
        raise ValueError(f"Chưa có {database}. Dùng --restore để tạo.")
    result = {"status": "PASS", "operation": operation, "database": database, "report_commit": commit,
              "dump_sha256": baseline["dump_sha256"], **observed}
    if args.output:
        with args.output.open("x", encoding="utf-8") as stream:
            json.dump(result, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
    print(f"PASS {database} · {len(observed['tables'])} bảng · PBIP {commit}", flush=True)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"Kiểm gói demo thất bại. {error}")
