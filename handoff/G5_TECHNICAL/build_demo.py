"""Build a reproducible demo ZIP from one immutable Git revision."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo

from prepare_demo import ROOT, REPORT

PACKAGE_PATHS = (
    REPORT, "handoff/TV3_G3/workforce_g3.dump", "handoff/TV3_G3/workforce_g3.dump.sha256",
    "handoff/G5_TECHNICAL/prepare_demo.py", "handoff/G5_TECHNICAL/qa_dax.py",
    "handoff/G5_TECHNICAL/demo_database.json", "handoff/G5_TECHNICAL/DUNG_CHUNG.md",
    "handoff/G5_TECHNICAL/dashboard_checklist.csv",
    "evidence/TV3_week4/sql_dax_checks.py", "reports/week4/sql_dax_reference.csv",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    commit = subprocess.check_output(["git", "rev-parse", "--verify", "HEAD"],
                                     cwd=ROOT, text=True).strip()
    archive = subprocess.check_output(["git", "archive", "--format=zip", commit, "--", *PACKAGE_PATHS], cwd=ROOT)
    with ZipFile(BytesIO(archive)) as source:
        payload = {name: source.read(name) for name in source.namelist() if not name.endswith("/")}
    with TemporaryDirectory(prefix="g5-bundle-", dir=args.output.parent) as work:
        bundle = Path(work) / "Nhom13_G5.bundle"
        subprocess.run(["git", "bundle", "create", str(bundle.resolve()), "HEAD"], cwd=ROOT, check=True)
        bundle_head = subprocess.check_output(["git", "bundle", "list-heads", str(bundle.resolve())], text=True).split()[0]
        if bundle_head != commit:
            raise ValueError("The checkout changed while building the package")
        payload[bundle.name] = bundle.read_bytes()
    manifest = {
        "schema": "nhom13.g5.demo.v1", "commit": commit, "database_baseline": "handoff/G5_TECHNICAL/demo_database.json",
        "files": {name: sha256(data).hexdigest() for name, data in sorted(payload.items())},
    }
    payload["demo_manifest.json"] = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode()
    with args.output.open("xb") as stream, ZipFile(stream, "w") as output:
        for name, data in sorted(payload.items()):
            info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            output.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    print(f"{args.output}\nCommit {commit}\nSHA-256 {sha256(args.output.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
