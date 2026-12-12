import subprocess
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "timing.py"


class TimingTests(unittest.TestCase):
    def run_timing(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args], capture_output=True, text=True
        )

    def test_missed_friday_deadline_and_monday_closure(self):
        result = self.run_timing("2026-12-11", "1", "--closed", "2026-12-14")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "2026-12-15")

    def test_window_excludes_anchor_and_closures_across_year_end(self):
        result = self.run_timing(
            "2026-12-23", "5", "7", "--closed", "2026-12-25",
            "--closed", "2027-01-01", "--as-of", "2027-01-03",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            "2026-12-31 to 2027-01-05",
            "5 business days elapsed",
            "First working date on or after 2027-01-03: 2027-01-04",
        ])

    def test_weekend_anchor(self):
        result = self.run_timing("2026-12-12", "1", "2")
        self.assertEqual(result.stdout.strip(), "2026-12-14 to 2026-12-15")

    def test_reject_bad_windows(self):
        for args in [("0",), ("7", "5"), ("1", "--as-of", "2026-12-10")]:
            with self.subTest(args=args):
                result = self.run_timing("2026-12-11", *args)
                self.assertEqual(result.returncode, 2)
                self.assertIn("timing.py: error:", result.stderr)
