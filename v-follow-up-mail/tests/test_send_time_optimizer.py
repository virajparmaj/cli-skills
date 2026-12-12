import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "send_time_optimizer.py"


class DeliveryTests(unittest.TestCase):
    def run_cli(self, *args, code=0):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), *args], capture_output=True, text=True
        )
        self.assertEqual(result.returncode, code, result.stderr)
        return result.stdout if not code else result.stderr

    def test_midweek_and_both_clocks(self):
        output = self.run_cli(
            "initial", "--recipient", "America/Los_Angeles", "--as-of", "2026-12-11T15:00-06:00"
        )
        self.assertIn("Tue 2026-12-15 09:00 PST", output)
        self.assertIn("Tue 2026-12-15 11:00 CST", output)
        self.assertIn("11:00 PST", output)
        self.assertIn("13:00 CST", output)

    def test_conversion_uses_future_dst_and_sender_date(self):
        output = self.run_cli(
            "due",
            "--recipient",
            "America/New_York",
            "--anchor",
            "2027-03-16",
            "--as-of",
            "2027-03-10T15:00-06:00",
            "--sender",
            "Pacific/Honolulu",
        )
        self.assertIn("09:00 EDT", output)
        self.assertIn("03:00 HST", output)
        output = self.run_cli(
            "due",
            "--recipient",
            "Asia/Tokyo",
            "--anchor",
            "2026-12-15",
            "--as-of",
            "2026-12-10T09:00-06:00",
        )
        self.assertIn("Mon 2026-12-14 18:00 CST", output)

    def test_first_and_justified_second_use_different_anchors(self):
        options = [
            "--recipient",
            "America/Chicago",
            "--as-of",
            "2026-12-09T09:00-06:00",
            "--closed",
            "2026-12-25",
            "--closed",
            "2027-01-01",
        ]
        first = self.run_cli("reminder", "--anchor", "2026-12-09", *options)
        self.assertIn("Eligible 2026-12-16 through 2026-12-18", first)
        self.assertIn("Wed 2026-12-16 09:00", first)
        second = self.run_cli("second", "--anchor", "2026-12-16", *options)
        self.assertIn("Eligible 2026-12-28 through 2026-12-31", second)
        self.assertIn("Tue 2026-12-29 09:00", second)

    def test_promise_and_headquarters_assumption(self):
        output = self.run_cli(
            "promised",
            "--hq",
            "America/Denver",
            "--anchor",
            "2026-12-11",
            "--as-of",
            "2026-12-10T09:00-06:00",
            "--closed",
            "2026-12-14",
        )
        self.assertIn("low confidence", output)
        self.assertIn("Tue 2026-12-15 09:00 MST", output)
        self.assertIn("10:00 CST", output)

    def test_hard_cutoff_beats_weekday_and_preferred_hour(self):
        output = self.run_cli(
            "application",
            "--recipient",
            "America/New_York",
            "--as-of",
            "2026-12-11T07:20-05:00",
            "--deadline",
            "2026-12-11T07:30-06:00",
        )
        self.assertIn("Fri 2026-12-11 08:00 EST", output)
        self.assertNotIn("Alternative", output)

    def test_no_early_or_past_reminders(self):
        options = [
            "reminder",
            "--anchor",
            "2026-12-11",
            "--days",
            "3",
            "5",
            "--recipient",
            "America/Chicago",
        ]
        for now, limit in [("2026-12-12", "2026-12-16"), ("2026-12-21", "2026-12-22")]:
            output = self.run_cli(
                *options, "--as-of", now + "T13:00-06:00", "--deadline", limit + "T08:00-06:00"
            )
            self.assertIn("Eligible 2026-12-16 through 2026-12-18", output)
            self.assertNotIn("Recommended", output)

    def test_partial_morning_and_nonstandard_calendar(self):
        output = self.run_cli(
            "promised",
            "--anchor",
            "2026-12-10",
            "--recipient",
            "America/Chicago",
            "--workdays",
            "7",
            "1",
            "2",
            "3",
            "4",
            "--as-of",
            "2026-12-10T15:30-06:00",
            "--not-before",
            "2026-12-13T11:20:30-06:00",
        )
        self.assertIn("Sun 2026-12-13 11:21 CST", output)

    def test_missing_or_invalid_inputs(self):
        for args in [
            ("initial",),
            ("initial", "--recipient", "Unknown/City"),
            ("second", "--recipient", "America/Chicago"),
            (
                "reminder",
                "--recipient",
                "America/Chicago",
                "--anchor",
                "2026-12-11",
                "--days",
                "7",
                "5",
            ),
            ("initial", "--as-of", "2026-12-11T11:00", "--recipient", "America/Chicago"),
        ]:
            with self.subTest(args=args):
                self.assertIn("error:", self.run_cli(*args, code=2))


if __name__ == "__main__":
    unittest.main()
