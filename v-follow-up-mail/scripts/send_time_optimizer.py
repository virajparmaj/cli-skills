"""Recommend email delivery slots. All calendar dates use the recipient's time zone."""

import argparse
from datetime import date, datetime, time, timedelta
from itertools import islice
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from timing import DAY, working_dates

INTERVALS = {"reminder": (5, 7), "second": (7, 10), "promised": (1, 1)}
DAY_PRIORITY = (1, 0, 0, 0, 2, 3, 3)  # Mon–Sun, stable chronological order within tiers.


def instant(value: str) -> datetime:
    result = datetime.fromisoformat(value)
    if result.tzinfo is None:
        raise argparse.ArgumentTypeError("include a UTC offset, e.g. 2026-12-11T09:00-06:00")
    return result


def zone(value: str) -> ZoneInfo:
    try:
        return ZoneInfo(value)
    except ZoneInfoNotFoundError:
        raise argparse.ArgumentTypeError(f"unknown IANA time zone {value!r}") from None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=["initial", "application", "due", *INTERVALS])
    locations = parser.add_mutually_exclusive_group(required=True)
    locations.add_argument("--recipient", type=zone, help="Recipient's IANA zone")
    locations.add_argument("--hq", type=zone, help="Assumed headquarters zone if location unknown")
    parser.add_argument("--sender", type=zone, default="America/Chicago")
    parser.add_argument("--anchor", type=date.fromisoformat, help="Event, promised or due date")
    parser.add_argument("--days", nargs=2, type=int, metavar=("FIRST", "LAST"))
    parser.add_argument("--closed", action="append", type=date.fromisoformat, default=[])
    parser.add_argument(
        "--workdays",
        nargs="+",
        type=int,
        choices=range(1, 8),
        default=range(1, 6),
        help="ISO weekdays, Monday=1",
    )
    parser.add_argument("--as-of", type=instant, help="Current instant with UTC offset")
    parser.add_argument("--not-before", type=instant, help="Additional earliest instant")
    parser.add_argument("--deadline", type=instant, help="Must arrive before this instant")
    args = parser.parse_args()
    if (args.kind in INTERVALS or args.kind == "due") != bool(args.anchor):
        parser.error("--anchor is required only for reminder, second, promised and due")
    if args.days and (args.kind not in INTERVALS or not 1 <= args.days[0] <= args.days[1]):
        parser.error("--days requires a follow-up and 1 <= FIRST <= LAST")
    return args


def eligible_dates(args: argparse.Namespace, earliest: datetime) -> list[date]:
    """Calculate the stage window before applying any hour or weekday preference."""
    closed = set(args.closed)
    weekdays = {number - 1 for number in args.workdays}
    if args.kind in INTERVALS:
        first, last = args.days or INTERVALS[args.kind]
        calendar = working_dates(args.anchor + DAY, closed, weekdays)
        dates = list(islice(calendar, first - 1, last))
        print(
            f"Eligible {dates[0]} through {dates[-1]} ({first}–{last} business days after {args.anchor})"
        )
        return dates
    if args.kind == "due":
        return (
            [args.anchor] if args.anchor.weekday() in weekdays and args.anchor not in closed else []
        )
    return list(islice(working_dates(earliest.date(), closed, weekdays), len(weekdays)))


def recommend(args: argparse.Namespace, earliest: datetime) -> list[datetime]:
    days = eligible_dates(args, earliest)
    if not args.deadline and args.kind != "promised":
        days.sort(key=lambda day: DAY_PRIORITY[day.weekday()])
    # Round up so a suggestion never precedes the current instant or a time constraint.
    if earliest.second or earliest.microsecond:
        earliest = earliest.replace(second=0, microsecond=0) + timedelta(minutes=1)
    for day in days:
        start = datetime.combine(day, time(8), earliest.tzinfo)
        first = max(start, earliest)
        end = start.replace(hour=12)
        if args.deadline:
            end = min(end, args.deadline.astimezone(earliest.tzinfo))
        if first >= end:
            continue
        # Prefer 09:00 and a late-morning alternative when both fit.
        preferred = max(first, start.replace(hour=9))
        if preferred >= end:
            preferred = first
        for other in (start.replace(hour=11), first, preferred + timedelta(minutes=30)):
            if first <= other < end and other != preferred:
                return [preferred, other]
        return [preferred]
    return []


def main() -> None:
    args = parse_args()
    recipient = args.recipient or args.hq
    now = args.as_of or datetime.now(recipient)
    earliest = max(now, args.not_before or now).astimezone(recipient)
    print(
        "Assuming headquarters zone (low confidence)."
        if args.hq
        else "Using supplied recipient zone."
    )
    slots = recommend(args, earliest)
    if not slots:
        print(
            "No remaining morning slot in bounds. Recheck the deadline, calendar and stage before proceeding."
        )
        return
    for label, slot in zip(("Recommended", "Alternative"), slots):
        local = slot.astimezone(args.sender)
        print(
            f"{label}: {slot:%a %Y-%m-%d %H:%M %Z} ({recipient}) / {local:%a %Y-%m-%d %H:%M %Z} ({args.sender})"
        )
    reason = "Deadline takes priority" if args.deadline else "Within the eligible working dates"
    print(
        f"{reason}. Morning is a commercial outreach hypothesis. Confidence for hiring outcomes is low."
    )


if __name__ == "__main__":
    main()
