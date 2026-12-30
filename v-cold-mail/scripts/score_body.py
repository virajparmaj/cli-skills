"""Compute editorial fit from human ratings. No email text or external access."""
import argparse
from fractions import Fraction
from pathlib import Path

GUIDE = Path(__file__).resolve().parents[1] / "references/evaluation.md"


def profiles():
    section = GUIDE.read_text(encoding="utf-8").split("## Select one column")[1].split("## Adapt")[0]
    table = [[cell.strip() for cell in line.strip("|").split("|")]
             for line in section.splitlines() if line.startswith("|")]
    names = table[0][1:]
    rows = table[2:]
    if len(rows) != 8 or any(len(row) != len(names) + 1 for row in rows):
        raise ValueError("Expected eight aligned rubric rows")
    weights = {name.lower(): tuple(int(row[i]) for row in rows)
               for i, name in enumerate(names, 1)}
    if any(sum(column) != 100 or min(column) <= 0 for column in weights.values()):
        raise ValueError("Each profile needs positive weights totaling 100")
    return weights


def compare(profile, drafts):
    weights = profiles()[profile]
    if not drafts or any(len(d) != len(weights) or set(d) - set("01234-") for d in drafts):
        raise ValueError("Supply eight ratings per draft using 0 to 4 or -")
    active = [i for i, value in enumerate(drafts[0]) if value != "-"]
    if not active or any([i for i, v in enumerate(d) if v != "-"] != active for d in drafts):
        raise ValueError("Use the same nonempty set of criteria for every draft")
    scale = Fraction(25, sum(weights[i] for i in active))
    totals = [sum(int(d[i]) * weights[i] for i in active) * scale for d in drafts]
    best = max(totals)
    # A leader can fall or a challenger can rise by one rating.
    leader = drafts[totals.index(best)]
    close = []
    for index, (draft, total) in enumerate(zip(drafts, totals), start=1):
        if any(best - total <= weights[i] * scale and (leader[i] != "0" or draft[i] != "4")
               for i in active):
            close.append(index)
    return totals, close


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=profiles())
    parser.add_argument("drafts", nargs="+", help="Eight ratings in guide order. Use -- before leading dashes.")
    args = parser.parse_args()
    try:
        totals, close = compare(args.profile, args.drafts)
    except ValueError as exc:
        parser.error(str(exc))
    print(args.profile, "weights", *profiles()[args.profile])
    for i, total in enumerate(totals, start=1):
        print(f"Draft {i} {args.drafts[i-1]}  {int(total + Fraction(1, 2))}/100")
    if len(close) > 1:
        print("Potential near tie among drafts", *close)


if __name__ == "__main__":
    main()
