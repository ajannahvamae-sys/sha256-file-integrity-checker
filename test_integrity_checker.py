"""Automated tests for the command-line integrity checker."""
import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name("integrity_checker.py")


class IntegrityCheckerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.target = Path(self.temp.name) / "sample.txt"
        self.target.write_bytes(b"Cybersecurity lab\n")
        self.baseline = self.target.with_name("sample.txt.sha256")

    def run_checker(self, action, target=None):
        return subprocess.run(
            [sys.executable, str(SCRIPT), action, str(target or self.target)],
            capture_output=True, text=True, check=False
        )

    def test_hash_matches_hashlib(self):
        result = self.run_checker("hash")
        self.assertEqual(result.returncode, 0)
        self.assertIn(hashlib.sha256(self.target.read_bytes()).hexdigest(), result.stdout)

    def test_unchanged_file_passes(self):
        self.assertEqual(self.run_checker("baseline").returncode, 0)
        result = self.run_checker("verify")
        self.assertEqual(result.returncode, 0)
        self.assertIn("PASS:", result.stdout)

    def test_modified_file_fails(self):
        self.assertEqual(self.run_checker("baseline").returncode, 0)
        self.target.write_bytes(b"Changed\n")
        result = self.run_checker("verify")
        self.assertEqual(result.returncode, 1)
        self.assertIn("FAIL:", result.stdout)

    def test_baseline_cannot_be_overwritten(self):
        self.assertEqual(self.run_checker("baseline").returncode, 0)
        trusted = self.baseline.read_bytes()
        self.target.write_bytes(b"Changed\n")
        self.assertEqual(self.run_checker("baseline").returncode, 2)
        self.assertEqual(self.baseline.read_bytes(), trusted)

    def test_missing_baseline_returns_error(self):
        self.assertEqual(self.run_checker("verify").returncode, 2)

    def test_invalid_baseline_returns_error(self):
        self.baseline.write_text("not a hash", encoding="ascii")
        self.assertEqual(self.run_checker("verify").returncode, 2)

    def test_missing_target_returns_error(self):
        self.assertEqual(self.run_checker("hash", self.target.parent / "missing.txt").returncode, 2)


if __name__ == "__main__":
    unittest.main()
