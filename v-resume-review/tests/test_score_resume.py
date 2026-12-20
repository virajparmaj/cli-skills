"""Unit tests for v-resume-review rubric scorer."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import score_resume as sr  # noqa: E402


class ScoreResumeTests(unittest.TestCase):
    def test_all_model_weights_sum_to_100(self):
        for name, weights in sr.MODELS.items():
            self.assertEqual(sum(weights.values()), 100, f"{name} weights must sum to 100")

    def test_overall_perfect_and_partial_scores(self):
        self.assertIn("problem_to_decision", sr.OVERALL_WEIGHTS)
        self.assertEqual(sr.OVERALL_WEIGHTS["problem_to_decision"], 12)
        self.assertEqual(len(sr.OVERALL_WEIGHTS), 9)

        full = {k: 4 for k in sr.OVERALL_WEIGHTS}
        res = sr.calculate_score("overall", full)
        self.assertEqual(res["final_score"], 100.0)
        self.assertEqual(res["band"], "Strong resume evidence")

        half = {k: 2 for k in sr.OVERALL_WEIGHTS}
        res_half = sr.calculate_score("overall", half)
        self.assertEqual(res_half["final_score"], 50.0)
        self.assertEqual(res_half["band"], "Material weaknesses")

    def test_role_model_scoring_and_bands(self):
        ratings = {
            "role_domain_alignment": 3,
            "technical_methodological_depth": 4,
            "research_model_project_quality": 3,
            "business_investment_risk_relevance": 2,
            "programming_implementation": 4,
            "evidence_measurable_outcomes": 3,
            "communication_presentation": 3,
        }
        # Quant research: 11.25 + 25 + 15 + 5 + 15 + 7.5 + 3.75 = 82.5
        res = sr.calculate_score("quant_research", ratings)
        self.assertEqual(res["final_score"], 82.5)
        self.assertEqual(res["band"], "Competitive presentation")

    def test_deductions_are_capped_at_15_and_floored_at_zero(self):
        ratings = {k: 3 for k in sr.OVERALL_WEIGHTS}  # 75.0
        deductions = {
            "fabricated_or_misleading": 12,
            "unsupported_ownership": 5,
            "repetitive_bullets": 3,
        }
        res = sr.calculate_score("overall", ratings, deductions)
        self.assertEqual(res["raw_deduction"], 20.0)
        self.assertEqual(res["capped_deduction"], 15.0)
        self.assertEqual(res["final_score"], 60.0)
        self.assertEqual(res["band"], "Needs targeted improvement")

        zero_ratings = {k: 0 for k in sr.OVERALL_WEIGHTS}
        res_zero = sr.calculate_score("overall", zero_ratings, {"repetitive_bullets": 2})
        self.assertEqual(res_zero["final_score"], 0.0)
        self.assertEqual(res_zero["band"], "Not sufficiently demonstrated")

    def test_validation_rejects_bad_keys_ratings_and_penalty_bounds(self):
        valid = {k: 2 for k in sr.OVERALL_WEIGHTS}
        with self.assertRaises(ValueError):
            sr.calculate_score("unknown_model", valid)
        with self.assertRaises(ValueError):
            sr.calculate_score("overall", {**valid, "extra": 2})
        with self.assertRaises(ValueError):
            sr.calculate_score("overall", {**valid, "role_relevance": 5})
        with self.assertRaises(ValueError):
            sr.calculate_score("overall", valid, {"repetitive_bullets": 10})

    def test_cli_json_output(self):
        import io
        from contextlib import redirect_stdout
        import json

        ratings_json = json.dumps({k: 3 for k in sr.ROLE_MODELS["data_science"]})
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = sr.main(["--model", "data_science", "--ratings", ratings_json, "--json"])
        self.assertEqual(code, 0)
        payload = json.loads(buf.getvalue())
        self.assertEqual(payload["final_score"], 75.0)


if __name__ == "__main__":
    unittest.main()
