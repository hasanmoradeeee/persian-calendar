# Persian Calendar (Python)

A small Python project that provides Persian (Jalali) date/time support: conversion from Gregorian to Jalali, formatting, and a simple CLI.

Features
- Convert Gregorian date/time to Persian (Jalali) date/time
- Get current Persian date/time
- Format Persian datetime strings
- Lightweight: no external dependencies

Quick start
1. Install (recommended in a virtualenv)
   - If using the project as a package: pip install -e .

2. Run the CLI for current Persian date/time:
   ```
   python -m persian_calendar.cli now
   ```

3. Use in Python:
   ```py
   from persian_calendar import jalali
   from datetime import datetime

   j = jalali.from_gregorian(datetime.utcnow())
   print(j)  # e.g. "1404-08-12 14:03:22"
   print(jalali.format_jalali(j, "%Y/%m/%d %H:%M:%S"))
   ```

Files
- persian_calendar/jalali.py: Conversion and formatting logic
- persian_calendar/cli.py: Command-line interface
- pyproject.toml: Minimal project metadata for pip / tools
- README.md: This file
- tests/test_jalali.py: Simple unit tests

License
MIT