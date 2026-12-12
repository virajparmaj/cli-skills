"""Calculate business-day windows on a Monday–Friday calendar."""

import argparse
from datetime import date, timedelta
from typing import Collection, Iterator

DAY = timedelta(days=1)


def working_dates(
    start: date, closed: set[date], weekdays: Collection[int] = range(5)
) -> Iterator[date]:
    """Yield working dates starting on or after start, including start if open."""
    while True:
        if start.weekday() in weekdays and start not in closed:
            yield start
        start += DAY


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("anchor", type=date.fromisoformat, help="Event date YYYY-MM-DD (day zero)")
    parser.add_argument("first", type=int, help="First business day after the event")
    parser.add_argument("last", nargs="?", type=int, help="Last business day in the window")
    parser.add_argument(
        "--closed",
        action="append",
        type=date.fromisoformat,
        default=[],
        help="Holiday or office closure YYYY-MM-DD (repeatable)",
    )
    parser.add_argument("--as-of", type=date.fromisoformat, help="Count days through YYYY-MM-DD")
    args = parser.parse_args()
    last = args.first if args.last is None else args.last
    if not 1 <= args.first <= last:
        parser.error("require 1 <= first <= last")
    if args.as_of and args.as_of < args.anchor:
        parser.error("--as-of precedes the event")

    closed = set(args.closed)

    dates = working_dates(args.anchor + DAY, closed)
    for count in range(1, last + 1):
        day = next(dates)
        if count == args.first:
            start = day
    print(start if start == day else f"{start} to {day}")

    if args.as_of:
        elapsed = 0
        for day in working_dates(args.anchor + DAY, closed):
            if day > args.as_of:
                break
            elapsed += 1
        print(f"{elapsed} business days elapsed")
        day = next(working_dates(args.as_of, closed))
        print(f"First working date on or after {args.as_of}: {day}")


if __name__ == "__main__":
    main()
