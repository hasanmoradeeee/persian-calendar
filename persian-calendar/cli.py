"""
Simple command-line interface for the persian-calendar package.

Usage:
  python -m persian_calendar.cli now            # print current Jalali datetime (local)
  python -m persian_calendar.cli now --utc      # print current Jalali datetime in UTC
  python -m persian_calendar.cli convert YYYY MM DD [HH MM SS]
    # convert a Gregorian date/time to Jalali

Examples:
  python -m persian_calendar.cli convert 2025 11 03 15 30 00
"""

import argparse
from datetime import datetime, timezone
from .jalali import from_gregorian, now_jalali, format_jalali

def main(argv=None):
    parser = argparse.ArgumentParser(prog="persian-calendar", description="Persian (Jalali) date/time utilities")
    sub = parser.add_subparsers(dest="command", required=True)

    p_now = sub.add_parser("now", help="Show current Jalali date/time")
    p_now.add_argument("--utc", action="store_true", help="Use UTC time")

    p_conv = sub.add_parser("convert", help="Convert Gregorian date/time to Jalali")
    p_conv.add_argument("year", type=int)
    p_conv.add_argument("month", type=int)
    p_conv.add_argument("day", type=int)
    p_conv.add_argument("hour", nargs="?", type=int, default=0)
    p_conv.add_argument("minute", nargs="?", type=int, default=0)
    p_conv.add_argument("second", nargs="?", type=int, default=0)
    p_conv.add_argument("--format", "-f", default="%Y-%m-%d %H:%M:%S", help="Output format")

    args = parser.parse_args(argv)

    if args.command == "now":
        if args.utc:
            j = now_jalali(timezone.utc)
        else:
            j = now_jalali()
        print(format_jalali(j, "%Y-%m-%d %H:%M:%S"))
    elif args.command == "convert":
        dt = datetime(args.year, args.month, args.day, args.hour, args.minute, args.second)
        j = from_gregorian(dt)
        print(format_jalali(j, args.format))

if __name__ == "__main__":
    main()