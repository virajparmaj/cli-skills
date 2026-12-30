#!/usr/bin/env python3
"""Score and compare cold-outreach subject lines using subject-line-framework.json."""

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
import sys


DEFAULT_FRAMEWORK = Path(__file__).resolve().parents[1] / "references" / "subject-line-framework.json"
DIMENSIONS = ("Intent", "Relevance", "Forwardability", "Readability")
REQUIRED_TOP_KEYS = (
    "version",
    "scope",
    "order",
    "gates",
    "anchors",
    "mode_columns",
    "modes",
    "score",
    "zero_weight",
    "prompt",
    "refs",
    "cases",
)


def load_framework(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Framework must be a JSON object")
    return data


def mode_weights(framework, mode):
    modes = framework.get("modes", {})
    if mode not in modes:
        raise ValueError(f"Unknown mode {mode!r}; expected one of {sorted(modes)}")
    entry = modes[mode]
    if not isinstance(entry, list) or len(entry) != 5:
        raise ValueError(f"Invalid mode entry for {mode!r}")
    desc = entry[0]
    weights = [int(w) for w in entry[1:]]
    if any(w < 0 for w in weights) or sum(weights) != 100:
        raise ValueError(f"Mode {mode!r} weights must be non-negative and sum to 100")
    return desc, weights


def compute_score(weights, ratings):
    if not isinstance(ratings, list) or len(ratings) != 4:
        raise ValueError("Ratings must be a list of 4 integers (0-4)")
    parsed = []
    for value in ratings:
        if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value <= 4:
            raise ValueError(f"Rating {value!r} must be an integer between 0 and 4")
        parsed.append(value)
    total = sum(Decimal(w) * Decimal(r) for w, r in zip(weights, parsed)) / Decimal(4)
    return float(total.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def length_info(subject):
    words = len(subject.split())
    chars = len(subject)
    return {
        "words": words,
        "chars": chars,
        "within_guideline": 4 <= words <= 8 and 30 <= chars <= 55,
        "note": "Informational starting guideline (4-8 words, 30-55 chars); zero automatic score weight.",
    }


def parse_candidate(raw):
    obj = json.loads(raw) if isinstance(raw, str) else raw
    if not isinstance(obj, dict):
        raise ValueError("Each candidate must be a JSON object")
    subject = obj.get("subject")
    if not isinstance(subject, str) or not subject.strip():
        raise ValueError("Candidate 'subject' must be a non-empty string")
    reject = bool(obj.get("reject", False))
    reject_reason = obj.get("reject_reason", "")
    if not isinstance(reject_reason, str):
        raise ValueError("Candidate 'reject_reason' must be a string")
    ratings = obj.get("ratings")
    if reject and ratings is None:
        return {"subject": subject, "ratings": None, "reject": True, "reject_reason": reject_reason}
    if not isinstance(ratings, list) or len(ratings) != 4:
        raise ValueError(f"Candidate {subject!r}: 'ratings' must have 4 integers (0-4)")
    for value in ratings:
        if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value <= 4:
            raise ValueError(f"Candidate {subject!r}: rating {value!r} must be an integer between 0 and 4")
    return {"subject": subject, "ratings": ratings, "reject": reject, "reject_reason": reject_reason}


def evaluate_candidates(framework, mode, raw_candidates):
    if not raw_candidates:
        raise ValueError("At least one candidate is required")
    mode_desc, weights = mode_weights(framework, mode)
    results = []
    for item in raw_candidates:
        cand = parse_candidate(item)
        score = None if cand["reject"] else compute_score(weights, cand["ratings"])
        results.append({
            "subject": cand["subject"],
            "status": "reject" if cand["reject"] else "eligible",
            "reject_reason": cand["reject_reason"] if cand["reject"] else "",
            "ratings": cand["ratings"],
            "score": score,
            "length": length_info(cand["subject"]),
        })

    eligible = [r for r in results if r["status"] == "eligible"]
    eligible.sort(key=lambda r: (r["score"], r["ratings"][0], -r["length"]["words"], -r["length"]["chars"]), reverse=True)

    exact_tie = False
    tie_breaker = None
    near_tie_triggers = []
    winner = eligible[0]["subject"] if eligible else None

    if len(eligible) >= 2:
        first, second = eligible[0], eligible[1]
        if first["score"] == second["score"]:
            exact_tie = True
            if first["ratings"][0] != second["ratings"][0]:
                tie_breaker = "Higher Intent rating"
            elif first["length"]["words"] != second["length"]["words"]:
                tie_breaker = "Fewer words (verify manually whether removed words were unnecessary)"
            elif first["length"]["chars"] != second["length"]["chars"]:
                tie_breaker = "Fewer characters (verify manually whether shorter text preserves clarity)"
            else:
                tie_breaker = "Unresolved exact tie — pick the clearer honest intent with fewer unnecessary words"
        else:
            for idx, dim in enumerate(DIMENSIONS):
                if first["ratings"][idx] > 0:
                    lowered = list(first["ratings"])
                    lowered[idx] -= 1
                    new_score = compute_score(weights, lowered)
                    if new_score < second["score"]:
                        near_tie_triggers.append({
                            "dimension": dim,
                            "change": f"winner {first['ratings'][idx]}->{lowered[idx]}",
                            "adjusted_scores": {"winner": new_score, "runner_up": second["score"]},
                        })
                if second["ratings"][idx] < 4:
                    raised = list(second["ratings"])
                    raised[idx] += 1
                    new_score = compute_score(weights, raised)
                    if new_score > first["score"]:
                        near_tie_triggers.append({
                            "dimension": dim,
                            "change": f"runner_up {second['ratings'][idx]}->{raised[idx]}",
                            "adjusted_scores": {"winner": first["score"], "runner_up": new_score},
                        })

    return {
        "mode": mode,
        "mode_description": mode_desc,
        "weights": dict(zip(DIMENSIONS, weights)),
        "scope": framework.get("scope", ""),
        "candidates": results,
        "winner": winner,
        "exact_tie": exact_tie,
        "tie_breaker": tie_breaker,
        "near_tie": bool(near_tie_triggers),
        "near_tie_triggers": near_tie_triggers,
    }


def validate_framework(framework):
    errors = []
    missing = [key for key in REQUIRED_TOP_KEYS if key not in framework]
    if missing:
        errors.append(f"Missing top-level keys: {missing}")
        return {"valid": False, "errors": errors, "cases": 0, "refs": 0}

    if framework["mode_columns"] != ["description", *DIMENSIONS]:
        errors.append(f"Unexpected mode_columns: {framework['mode_columns']}")

    anchors = framework["anchors"]
    if not isinstance(anchors, dict) or set(anchors) != set(DIMENSIONS):
        errors.append(f"Anchors must contain exactly {list(DIMENSIONS)}")
    else:
        for dim in DIMENSIONS:
            if not isinstance(anchors[dim], list) or len(anchors[dim]) != 5:
                errors.append(f"Anchor {dim!r} must have 5 entries (ratings 0-4)")

    for mode in framework["modes"]:
        try:
            mode_weights(framework, mode)
        except ValueError as exc:
            errors.append(str(exc))

    refs = framework["refs"]
    ref_ids = set()
    if not isinstance(refs, list) or not refs:
        errors.append("'refs' must be a non-empty list")
    else:
        for ref in refs:
            rid = ref.get("id")
            if rid in ref_ids:
                errors.append(f"Duplicate ref id: {rid}")
            ref_ids.add(rid)
            for field in ("id", "author", "url", "finding"):
                if not ref.get(field):
                    errors.append(f"Ref {rid} missing {field!r}")
            url = str(ref.get("url", ""))
            if "utm_source=" in url:
                errors.append(f"Ref {rid} URL contains tracking query param: {url}")

    cases = framework["cases"]
    near_tie_cases = []
    seen_case_ids = set()
    if not isinstance(cases, list) or not cases:
        errors.append("'cases' must be a non-empty list")
    else:
        for case in cases:
            cid = case.get("id")
            if cid in seen_case_ids:
                errors.append(f"Duplicate case id: {cid}")
            seen_case_ids.add(cid)
            mode = case.get("mode")
            if mode not in framework["modes"]:
                errors.append(f"Case {cid}: unknown mode {mode!r}")
                continue
            _, weights = mode_weights(framework, mode)
            if case.get("source") not in ref_ids:
                errors.append(f"Case {cid}: unknown source ref {case.get('source')!r}")
            cands = []
            for label in ("a", "b"):
                entry = case.get(label)
                if not isinstance(entry, dict):
                    errors.append(f"Case {cid}.{label}: missing object")
                    continue
                status = entry.get("status")
                ratings = entry.get("ratings")
                recorded = entry.get("score")
                if status == "reject":
                    if recorded is not None:
                        errors.append(f"Case {cid}.{label}: rejected entry must have null score, got {recorded!r}")
                elif status == "eligible":
                    try:
                        expected = compute_score(weights, ratings)
                    except ValueError as exc:
                        errors.append(f"Case {cid}.{label}: {exc}")
                        continue
                    if recorded is None or abs(float(recorded) - expected) > 1e-9:
                        errors.append(f"Case {cid}.{label}: score {recorded!r} != expected {expected!r}")
                else:
                    errors.append(f"Case {cid}.{label}: invalid status {status!r}")
                    continue
                cands.append({
                    "subject": entry.get("line", ""),
                    "ratings": ratings,
                    "reject": status == "reject",
                    "reject_reason": "framework case rejection" if status == "reject" else "",
                })
            if len(cands) == 2 and all(isinstance(c["subject"], str) and c["subject"].strip() for c in cands):
                ev = evaluate_candidates(framework, mode, cands)
                if ev["winner"] != case["a"]["line"]:
                    errors.append(f"Case {cid}: expected winner {case['a']['line']!r}, got {ev['winner']!r}")
                if ev["near_tie"] or ev["exact_tie"]:
                    near_tie_cases.append(cid)

    return {
        "valid": not errors,
        "errors": errors,
        "cases": len(cases) if isinstance(cases, list) else 0,
        "refs": len(refs) if isinstance(refs, list) else 0,
        "near_tie_cases": near_tie_cases,
    }


def format_evaluation(result):
    w = result["weights"]
    lines = [
        f"Mode: {result['mode']} ({result['mode_description']})",
        f"Weights: Intent {w['Intent']}, Relevance {w['Relevance']}, Forwardability {w['Forwardability']}, Readability {w['Readability']}",
        f"Scope: {result['scope']}",
        "",
    ]
    for idx, cand in enumerate(result["candidates"], start=1):
        status = f"REJECT ({cand['reject_reason']})" if cand["status"] == "reject" else f"{cand['score']:.1f}/100"
        ratings = "".join(str(r) for r in cand["ratings"]) if cand["ratings"] is not None else "----"
        length = cand["length"]
        lines.append(
            f"{idx}. {cand['subject']} | {status} [{ratings}] | "
            f"{length['words']}w, {length['chars']}c"
        )
    lines.append("")
    if result["winner"] is None:
        lines.append("Winner: None (all candidates rejected)")
    else:
        lines.append(f"Winner: {result['winner']}")
    if result["exact_tie"]:
        lines.append(f"Exact tie: yes ({result['tie_breaker']})")
    if result["near_tie"]:
        triggers = ", ".join(
            f"{t['dimension']} ({t['change']}: {t['adjusted_scores']['winner']} vs {t['adjusted_scores']['runner_up']})"
            for t in result["near_tie_triggers"]
        )
        lines.append(f"Near tie: yes ({triggers})")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--framework", type=Path, default=DEFAULT_FRAMEWORK, help="Path to subject-line-framework.json")
    parser.add_argument("--validate", action="store_true", help="Validate the framework JSON and all recorded case scores")
    parser.add_argument("--mode", help="Mode code (R, P, D, N, T, X, U)")
    parser.add_argument("--candidate", action="append", default=[], help="Candidate JSON object (repeatable)")
    parser.add_argument("--file", help="JSON file with {mode, candidates}, or '-' for stdin")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    try:
        framework = load_framework(args.framework)
        if args.validate:
            report = validate_framework(framework)
            if args.json:
                print(json.dumps(report, indent=2))
            else:
                print(f"Framework valid={report['valid']} ({report['cases']} cases, {report['refs']} refs, "
                      f"near_tie_cases={report['near_tie_cases']})")
                for err in report["errors"]:
                    print(f"ERROR: {err}", file=sys.stderr)
            return 0 if report["valid"] else 1

        if args.file:
            if args.candidate:
                raise ValueError("Use either --file or --candidate, not both")
            payload_text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8")
            payload = json.loads(payload_text)
            if not isinstance(payload, dict):
                raise ValueError("Input JSON must be an object with 'mode' and 'candidates'")
            mode = args.mode or payload.get("mode")
            candidates = payload.get("candidates")
        else:
            mode = args.mode
            candidates = args.candidate

        if not mode:
            raise ValueError("--mode is required unless --validate is used")
        result = evaluate_candidates(framework, mode, candidates)
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(format_evaluation(result))
        return 0
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
