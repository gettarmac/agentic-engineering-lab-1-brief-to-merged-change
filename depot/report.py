"""The morning reports, run from the counter.

    python3 -m depot.report waiting --today 2026-03-09
    python3 -m depot.report collected
"""
import argparse
import sys

from depot import clock, parcels
from depot.money import format_cents

DEFAULT_DATA = "data/parcels.json"


def plural(count, word):
    return f"{count} {word}" + ("" if count == 1 else "s")


def print_waiting(rows, out):
    print("Waiting for pickup", file=out)
    for row in rows:
        parcel = row["parcel"]
        flag = "  RETURN TO SENDER" if row["overdue"] else ""
        print(f"{parcel['id']}  arrived {row['arrived'].isoformat()}  {row['days']} days{flag}", file=out)
    print(plural(len(rows), "parcel"), file=out)


def print_collected(rows, out):
    print("Collected parcels", file=out)
    for parcel in rows:
        day = clock.depot_date(parcel["collected_at"]).isoformat()
        print(f"{parcel['id']}  {day}  {parcel['courier']}  {format_cents(parcel['fee_cents'])}", file=out)
    total = sum(parcel["fee_cents"] for parcel in rows)
    print(f"{plural(len(rows), 'parcel')}, {format_cents(total)}", file=out)


def build_parser():
    parser = argparse.ArgumentParser(prog="depot.report")
    parser.add_argument("--data", default=DEFAULT_DATA, help="the parcels file")
    commands = parser.add_subparsers(dest="command", required=True)

    waiting = commands.add_parser("waiting", help="parcels still on the shelf")
    waiting.add_argument("--today", type=clock.parse_day, help="the depot's day, default today")

    commands.add_parser("collected", help="parcels that have been picked up")
    return parser


def main(argv=None, out=None):
    out = out or sys.stdout
    args = build_parser().parse_args(argv)
    rows = parcels.load(args.data)
    if args.command == "waiting":
        print_waiting(parcels.waiting(rows, args.today or clock.today()), out)
    elif args.command == "collected":
        print_collected(parcels.collected(rows), out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
