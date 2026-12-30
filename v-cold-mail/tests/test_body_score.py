"""Regression cases for editorial judgments. Text assessment is a separate forward test."""
import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "score_body.py"
spec = importlib.util.spec_from_file_location("score_body", SCRIPT)
body = importlib.util.module_from_spec(spec)
spec.loader.exec_module(body)


class BodyScoreTests(unittest.TestCase):
    def test_supplied_reference_and_sensitivity(self):
        totals, close = body.compare("manager", ["43433444", "43434444", "22222222"])
        self.assertEqual(totals, [87.5, 90, 50])
        self.assertEqual(close, [1, 2])

    def test_anchors_and_repeatability(self):
        self.assertEqual(set(body.profiles()), {
            "general", "routing", "manager", "technical", "founder", "peer"
        })
        drafts = ["00000000", "22222222", "44444444"]
        for profile in body.profiles():
            self.assertEqual(body.compare(profile, drafts), ([0, 50, 100], [3]))
            self.assertEqual(body.compare(profile, drafts[::-1]), ([100, 50, 0], [1]))

    def test_reader_changes_preference(self):
        # First draft demonstrates a benchmark, second grounds a bounded alumni question.
        drafts = ["32344333", "34321433"]
        technical, _ = body.compare("technical", drafts)
        peer, _ = body.compare("peer", drafts)
        self.assertGreater(technical[0], technical[1])
        self.assertLess(peer[0], peer[1])

    def test_pure_thanks_excludes_ask_but_missing_request_counts(self):
        self.assertEqual(body.compare("manager", ["44444-44"])[0], [100])
        self.assertEqual(body.compare("manager", ["44444044"])[0], [90])

    def test_invalid_or_inconsistent_comparisons(self):
        for drafts in ([], [""], ["--------"], ["55555555"], ["abcd2222"],
                       ["2222222"], ["22222222", "22222-22"]):
            with self.subTest(drafts=drafts), self.assertRaises(ValueError):
                body.compare("general", drafts)
