import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest


SKILL_DIR = Path(__file__).resolve().parents[1]
SCRIPT = SKILL_DIR / "scripts" / "score_subject.py"
FRAMEWORK = SKILL_DIR / "references" / "subject-line-framework.json"

spec = importlib.util.spec_from_file_location("score_subject", SCRIPT)
score_subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(score_subject)


class SubjectScoreTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.framework = score_subject.load_framework(FRAMEWORK)

    def test_framework_json_is_valid_and_matches_rubric(self):
        report = score_subject.validate_framework(self.framework)
        self.assertTrue(report["valid"], msg=report["errors"])
        self.assertEqual(report["cases"], 30)
        self.assertEqual(report["refs"], 14)

    def test_half_up_rounding_matches_framework_scores(self):
        # Mode N: [25, 35, 20, 20]; [3,2,4,4] => 305/4 = 76.25 -> 76.3 (not banker's 76.2)
        _, weights_n = score_subject.mode_weights(self.framework, "N")
        self.assertEqual(score_subject.compute_score(weights_n, [3, 2, 4, 4]), 76.3)
        # Mode D: [25, 35, 25, 15]; [4,4,4,3] => 385/4 = 96.25 -> 96.3 (not banker's 96.2)
        _, weights_d = score_subject.mode_weights(self.framework, "D")
        self.assertEqual(score_subject.compute_score(weights_d, [4, 4, 4, 3]), 96.3)

    def test_reject_overrides_perfect_ratings(self):
        result = score_subject.evaluate_candidates(
            self.framework,
            "X",
            [
                {"subject": "HN", "ratings": [4, 4, 4, 4]},
                {
                    "subject": "HN — software engineer",
                    "ratings": [4, 4, 4, 4],
                    "reject": True,
                    "reject_reason": "violates exact required subject",
                },
            ],
        )
        self.assertEqual(result["winner"], "HN")
        self.assertIsNone(result["candidates"][1]["score"])
        self.assertEqual(result["candidates"][1]["status"], "reject")

    def test_all_rejected_returns_no_winner(self):
        result = score_subject.evaluate_candidates(
            self.framework,
            "R",
            [
                {"subject": "Re: Quick question", "reject": True, "reject_reason": "fake Re:"},
            ],
        )
        self.assertIsNone(result["winner"])
        self.assertFalse(result["exact_tie"])
        self.assertFalse(result["near_tie"])

    def test_near_tie_detection_case_17(self):
        result = score_subject.evaluate_candidates(
            self.framework,
            "R",
            [
                {"subject": "Credit Analyst — Chicago — CA-82", "ratings": [4, 4, 4, 4]},
                {"subject": "Credit Analyst — UIUC statistics", "ratings": [4, 3, 4, 4]},
            ],
        )
        self.assertEqual(result["winner"], "Credit Analyst — Chicago — CA-82")
        self.assertTrue(result["near_tie"])
        dims = {t["dimension"] for t in result["near_tie_triggers"]}
        self.assertIn("Intent", dims)

    def test_exact_tie_uses_intent_then_length(self):
        result = score_subject.evaluate_candidates(
            self.framework,
            "U",
            [
                {"subject": "Risk analyst role inquiry", "ratings": [4, 3, 3, 4]},
                {"subject": "Credit modeling research note", "ratings": [3, 4, 3, 4]},
            ],
        )
        self.assertTrue(result["exact_tie"])
        self.assertEqual(result["winner"], "Risk analyst role inquiry")
        self.assertEqual(result["tie_breaker"], "Higher Intent rating")

    def test_invalid_inputs_fail_cleanly(self):
        with self.assertRaises(ValueError):
            score_subject.evaluate_candidates(self.framework, "Z", [{"subject": "x", "ratings": [4, 4, 4, 4]}])
        with self.assertRaises(ValueError):
            score_subject.evaluate_candidates(self.framework, "R", [{"subject": "x", "ratings": [5, 4, 4, 4]}])
        with self.assertRaises(ValueError):
            score_subject.evaluate_candidates(self.framework, "R", [{"subject": "x", "ratings": [True, 4, 4, 4]}])
        with self.assertRaises(ValueError):
            score_subject.evaluate_candidates(self.framework, "R", [])

    def test_cli_validate_and_stdin_scoring(self):
        val = subprocess.run(
            [sys.executable, str(SCRIPT), "--validate", "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(val.returncode, 0, msg=val.stderr)
        self.assertTrue(json.loads(val.stdout)["valid"])

        payload = json.dumps({
            "mode": "P",
            "candidates": [
                {"subject": "Credit modeling work across 10 economic regimes", "ratings": [4, 4, 3, 4]},
                {"subject": "UIUC statistics grad interested in lending", "ratings": [3, 2, 4, 4]},
            ],
        })
        run = subprocess.run(
            [sys.executable, str(SCRIPT), "--file", "-", "--json"],
            input=payload,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(run.returncode, 0, msg=run.stderr)
        data = json.loads(run.stdout)
        self.assertEqual(data["winner"], "Credit modeling work across 10 economic regimes")
        self.assertEqual(data["candidates"][0]["score"], 93.8)
        self.assertEqual(data["candidates"][1]["score"], 75.0)

        bad = subprocess.run(
            [sys.executable, str(SCRIPT), "--file", "-"],
            input="{not json",
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(bad.returncode, 1)


if __name__ == "__main__":
    unittest.main()
