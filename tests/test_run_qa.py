"""Check runner failure propagation and report isolation using tiny child scripts.

These tests verify the runner contract; they do not execute the G2 regressions.
"""
from contextlib import redirect_stderr, redirect_stdout
import csv
import importlib.util
import io
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("tv5_run_qa", Path(__file__).with_name("run_qa.py"))
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


class RunnerContractTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="tv5_runner_contract_")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "tests").mkdir()
        (self.root / "configs").mkdir()
        (self.root / "configs/.env.qa.local").write_text("# synthetic runner config\n")
        for path in runner.CHECKS.values():
            (self.root / path).write_text("print('synthetic child succeeded')\n")
        self.root_patch = patch.object(runner, "ROOT", self.root)
        self.root_patch.start()
        self.addCleanup(self.root_patch.stop)
        self.deps_patch = patch.object(runner, "missing_dependencies", return_value=[])
        self.deps_patch.start()
        self.addCleanup(self.deps_patch.stop)

    def run_runner(self, *args):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            return runner.main(list(args))

    def summary(self):
        directory = sorted((self.root / ".qa").iterdir())[-1]
        with (directory / "qa_summary.csv").open(encoding="utf-8-sig", newline="") as stream:
            return directory, list(csv.DictReader(stream))

    def test_success_logs_both_streams_and_records_exact_scope(self):
        (self.root / runner.CHECKS["source"]).write_text(
            "import sys\nprint('stdout proof')\nprint('stderr proof', file=sys.stderr)\n")
        self.assertEqual(self.run_runner(), 0)
        directory, rows = self.summary()
        self.assertEqual([row["status"] for row in rows], ["PASS"] * 3)
        self.assertEqual({row["scope"] for row in rows}, {"G2_REGRESSION_FIXTURES"})
        self.assertIn("stdout proof", (directory / "source.log").read_text())
        self.assertIn("stderr proof", (directory / "source.log").read_text())

    def test_child_failure_returns_nonzero_and_continues_other_groups(self):
        (self.root / runner.CHECKS["source"]).write_text("raise SystemExit(7)\n")
        self.assertEqual(self.run_runner(), 1)
        _, rows = self.summary()
        self.assertEqual([row["status"] for row in rows], ["FAIL", "PASS", "PASS"])
        self.assertEqual(rows[0]["actual_exit_code"], "7")

    def test_missing_config_marks_all_not_run(self):
        self.assertEqual(self.run_runner("--config", "configs/missing.local"), 2)
        _, rows = self.summary()
        self.assertEqual([row["status"] for row in rows], ["NOT_RUN"] * 3)
        self.assertTrue(all(not row["actual_exit_code"] for row in rows))
        self.assertTrue(all(not row["log_file"] for row in rows))

    def test_missing_script_marks_all_not_run(self):
        (self.root / runner.CHECKS["model"]).unlink()
        self.assertEqual(self.run_runner(), 2)
        _, rows = self.summary()
        self.assertEqual([row["status"] for row in rows], ["NOT_RUN"] * 3)

    def test_missing_dependencies_are_not_reported_as_executed(self):
        with patch.object(runner, "missing_dependencies", return_value=["psycopg"]):
            self.assertEqual(self.run_runner(), 2)
        _, rows = self.summary()
        self.assertTrue(all(row["status"] == "NOT_RUN" for row in rows))

    def test_relative_paths_work_outside_repository(self):
        previous = Path.cwd()
        elsewhere = self.root / "elsewhere"
        elsewhere.mkdir()
        try:
            os.chdir(elsewhere)
            self.assertEqual(self.run_runner("--config", "configs/.env.qa.local"), 0)
        finally:
            os.chdir(previous)
        self.assertEqual(len(list((self.root / ".qa").glob("TV5_Run_*"))), 1)
        self.assertFalse((elsewhere / ".qa").exists())

    def test_repeated_runs_keep_distinct_directories(self):
        self.assertEqual(self.run_runner(), 0)
        self.assertEqual(self.run_runner(), 0)
        self.assertEqual(len(list((self.root / ".qa").glob("TV5_Run_*"))), 2)

    def test_subset_reports_only_selected_groups(self):
        self.assertEqual(self.run_runner("--checks", "model"), 0)
        _, rows = self.summary()
        self.assertEqual([row["check"] for row in rows], ["model"])

    def test_optimized_python_is_rejected(self):
        with patch.dict(os.environ, {"PYTHONOPTIMIZE": "1"}):
            self.assertEqual(self.run_runner(), 2)
        _, rows = self.summary()
        self.assertTrue(all(row["status"] == "NOT_RUN" for row in rows))

    def test_launch_error_is_nonzero_and_not_pass(self):
        with patch.object(runner.subprocess, "run", side_effect=OSError("test launch failure")):
            self.assertEqual(self.run_runner(), 1)
        _, rows = self.summary()
        self.assertEqual([row["status"] for row in rows], ["ERROR"] * 3)

    def test_interruption_preserves_partial_summary(self):
        with patch.object(runner.subprocess, "run", side_effect=KeyboardInterrupt):
            self.assertEqual(self.run_runner(), 130)
        _, rows = self.summary()
        self.assertEqual([row["status"] for row in rows], ["INTERRUPTED", "NOT_RUN", "NOT_RUN"])


if __name__ == "__main__":
    unittest.main()
