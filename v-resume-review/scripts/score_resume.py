#!/usr/bin/env python3
"""Deterministic rubric scorer for v-resume-review."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any


OVERALL_WEIGHTS: dict[str, int] = {
    "role_relevance": 15,
    "technical_credibility": 18,
    "experience_project_quality": 15,
    "achievement_outcomes": 12,
    "skills_substantiation": 8,
    "education_foundation": 5,
    "communication_readability": 10,
    "ats_integrity": 5,
    "problem_to_decision": 12,
}

ROLE_MODELS: dict[str, dict[str, int]] = {
    "quant_research": {
        "role_domain_alignment": 15,
        "technical_methodological_depth": 25,
        "research_model_project_quality": 20,
        "business_investment_risk_relevance": 10,
        "programming_implementation": 15,
        "evidence_measurable_outcomes": 10,
        "communication_presentation": 5,
    },
    "investment_research": {
        "role_domain_alignment": 15,
        "technical_methodological_depth": 15,
        "research_model_project_quality": 15,
        "business_investment_risk_relevance": 20,
        "programming_implementation": 10,
        "evidence_measurable_outcomes": 15,
        "communication_presentation": 10,
    },
    "portfolio_analytics": {
        "role_domain_alignment": 10,
        "technical_methodological_depth": 15,
        "research_model_project_quality": 15,
        "business_investment_risk_relevance": 20,
        "programming_implementation": 15,
        "evidence_measurable_outcomes": 15,
        "communication_presentation": 10,
    },
    "credit_fraud_ml": {
        "role_domain_alignment": 10,
        "technical_methodological_depth": 20,
        "research_model_project_quality": 15,
        "business_investment_risk_relevance": 20,
        "programming_implementation": 15,
        "evidence_measurable_outcomes": 15,
        "communication_presentation": 5,
    },
    "data_science": {
        "role_domain_alignment": 10,
        "technical_methodological_depth": 20,
        "research_model_project_quality": 20,
        "business_investment_risk_relevance": 10,
        "programming_implementation": 15,
        "evidence_measurable_outcomes": 15,
        "communication_presentation": 10,
    },
}

MODELS: dict[str, dict[str, int]] = {
    "overall": OVERALL_WEIGHTS,
    **ROLE_MODELS,
}

PENALTY_BOUNDS: dict[str, tuple[float, float]] = {
    "fabricated_or_misleading": (5.0, 15.0),
    "unsupported_ownership": (2.0, 5.0),
    "misrepresented_performance": (3.0, 8.0),
    "repetitive_bullets": (1.0, 3.0),
    "keyword_stuffing": (1.0, 3.0),
    "unexplained_acronyms": (1.0, 2.0),
    "readability_or_parsing_defect": (1.0, 5.0),
}

DEDUCTION_CAP = 15.0


def score_band(score: float) -> str:
    """Return the descriptive resume-quality band for a 0-100 score."""
    if score >= 85:
        return "Strong resume evidence"
    if score >= 70:
        return "Competitive presentation"
    if score >= 55:
        return "Needs targeted improvement"
    if score >= 40:
        return "Material weaknesses"
    return "Not sufficiently demonstrated"


def calculate_score(
    model: str,
    ratings: dict[str, float],
    deductions: dict[str, float] | None = None,
) -> dict[str, Any]:
    """Compute weighted rubric points, capped deductions, final score, and band."""
    if model not in MODELS:
        raise ValueError(f"Unknown model {model!r}. Expected one of: {', '.join(MODELS)}")

    weights = MODELS[model]
    expected_keys = set(weights)
    provided_keys = set(ratings)
    missing = sorted(expected_keys - provided_keys)
    extra = sorted(provided_keys - expected_keys)
    if missing or extra:
        parts = []
        if missing:
            parts.append(f"missing keys {missing}")
        if extra:
            parts.append(f"unexpected keys {extra}")
        raise ValueError(f"Ratings mismatch for {model}: {'; '.join(parts)}")

    breakdown: dict[str, dict[str, float]] = {}
    raw_total = 0.0
    for key, weight in weights.items():
        rating = ratings[key]
        if isinstance(rating, bool) or not isinstance(rating, (int, float)) or not (0 <= rating <= 4):
            raise ValueError(f"Rating for {key!r} must be a number in [0, 4], got {rating!r}")
        points = round((float(rating) / 4.0) * weight, 2)
        breakdown[key] = {"rating": float(rating), "weight": float(weight), "points": points}
        raw_total += points

    raw_total = round(raw_total, 2)

    applied_deductions: dict[str, float] = {}
    raw_deduction = 0.0
    if deductions:
        for defect, amount in deductions.items():
            if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount < 0:
                raise ValueError(f"Deduction for {defect!r} must be a non-negative number, got {amount!r}")
            if defect in PENALTY_BOUNDS:
                low, high = PENALTY_BOUNDS[defect]
                if not (low <= float(amount) <= high):
                    raise ValueError(
                        f"Deduction for {defect!r} must be within [{low:g}, {high:g}], got {amount!r}"
                    )
            applied_deductions[defect] = round(float(amount), 2)
            raw_deduction += float(amount)

    raw_deduction = round(raw_deduction, 2)
    capped_deduction = round(min(DEDUCTION_CAP, raw_deduction), 2)
    final_score = round(max(0.0, raw_total - capped_deduction), 2)

    return {
        "model": model,
        "raw_score": raw_total,
        "raw_deduction": raw_deduction,
        "capped_deduction": capped_deduction,
        "final_score": final_score,
        "band": score_band(final_score),
        "breakdown": breakdown,
        "deductions": applied_deductions,
    }


def format_markdown(result: dict[str, Any]) -> str:
    """Format a scoring result as a compact Markdown table."""
    lines = [
        f"Model: `{result['model']}` | Raw: {result['raw_score']:.2f}/100 | "
        f"Deductions: -{result['capped_deduction']:.2f} "
        f"(uncapped {result['raw_deduction']:.2f}, cap {DEDUCTION_CAP:g}) | "
        f"Final: **{result['final_score']:.2f}/100** ({result['band']})",
        "",
        "| Dimension | Rating (0–4) | Weight | Points |",
        "| --- | ---: | ---: | ---: |",
    ]
    for key, row in result["breakdown"].items():
        lines.append(
            f"| `{key}` | {row['rating']:g} | {row['weight']:g} | {row['points']:.2f} |"
        )
    if result["deductions"]:
        lines.append("")
        lines.append("Deductions: " + ", ".join(
            f"`{k}` (-{v:g})" for k, v in result["deductions"].items()
        ))
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Score a resume using the v-resume-review rubrics.")
    parser.add_argument("--model", required=True, choices=sorted(MODELS), help="Rubric model name.")
    parser.add_argument("--ratings", required=True, help="JSON object of dimension ratings (0-4).")
    parser.add_argument("--deductions", default="{}", help="Optional JSON object of penalty deductions.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args(argv)

    try:
        ratings = json.loads(args.ratings)
        deductions = json.loads(args.deductions)
        if not isinstance(ratings, dict) or not isinstance(deductions, dict):
            raise ValueError("--ratings and --deductions must decode to JSON objects")
        result = calculate_score(args.model, ratings, deductions)
    except (json.JSONDecodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(format_markdown(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
