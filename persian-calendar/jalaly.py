"""
Simple Gregorian <-> Jalali (Persian) conversion utilities.

Algorithm based on the classic Jalali conversion (works for the modern Jalali calendar).
This module focuses on converting a Python datetime (UTC or local) to a Jalali date + time tuple.
"""

from datetime import datetime, timezone, timedelta
from typing import NamedTuple, Tuple

class JalaliDateTime(NamedTuple):
    year: int
    month: int
    day: int
    hour: int
    minute: int
    second: int
    microsecond: int = 0

    def __str__(self) -> str:
        return f"{self.year:04d}-{self.month:02d}-{self.day:02d} {self.hour:02d}:{self.minute:02d}:{self.second:02d}"

# Helper functions
def _div(a: int, b: int) -> int:
    return a // b

def gregorian_to_jd(gy: int, gm: int, gd: int) -> int:
    """Convert Gregorian date to Julian Day Number (JDN)."""
    a = _div((14 - gm), 12)
    y = gy + 4800 - a
    m = gm + 12 * a - 3
    jdn = gd + _div((153 * m + 2), 5) + 365 * y + _div(y, 4) - _div(y, 100) + _div(y, 400) - 32045
    return jdn

def jd_to_jalali(jdn: int) -> Tuple[int, int, int]:
    """Convert Julian Day Number to Jalali (Persian) date."""
    # This implementation follows algorithms commonly used for Jalali conversion.
    jdn = int(jdn)
    depoch = jdn - gregorian_to_jd(622, 3, 21)  # March 21, 622 AD is near the epoch
    cycle = _div(depoch, 1029983)
    cyear = depoch % 1029983
    if cyear == 1029982:
        ycycle = 2820
    else:
        aux1 = _div(cyear, 366)
        aux2 = cyear % 366
        ycycle = _div((2134 * aux1 + 2816 * aux2 + 2815), 1028522) + aux1 + 1
    jy = ycycle + 2820 * cycle + 474
    if jy <= 0:
        jy -= 1
    # Find the first day of the Jalali year in JDN
    jalali_new_year_jdn = jalali_to_jd(jy, 1, 1)
    day_of_year = jdn - jalali_new_year_jdn + 1
    if day_of_year <= 186:
        jm = _div((day_of_year - 1), 31) + 1
        jd = (day_of_year - 1) % 31 + 1
    else:
        day_of_year -= 186
        jm = _div((day_of_year - 1), 30) + 7
        jd = (day_of_year - 1) % 30 + 1
    return jy, jm, jd

def jalali_to_jd(jy: int, jm: int, jd: int) -> int:
    """Convert a Jalali date to Julian Day Number."""
    jy = int(jy)
    jm = int(jm)
    jd = int(jd)
    epbase = jy - 474 if jy >= 0 else jy - 473
    epyear = 474 + (epbase % 2820)
    if jm <= 7:
        mdays = (jm - 1) * 31
    else:
        mdays = (jm - 1) * 30 + 6
    jdn = jd + mdays + _div((epyear * 682 - 110), 2816) + (epyear - 1) * 365 + _div(epbase, 2820) * 1029983 + (gregorian_to_jd(622, 3, 21) - 1)
    return jdn

def from_gregorian(dt: datetime) -> JalaliDateTime:
    """Convert a Python datetime (naive or timezone-aware) to JalaliDateTime.

    Note: If dt is naive it is treated as a Gregorian calendar local datetime; for consistent UTC use dt.astimezone(timezone.utc).
    """
    if dt.tzinfo is not None:
        # Convert microseconds and time to UTC-based datetime for reproducible date.
        dt = dt.astimezone(timezone.utc).replace(tzinfo=None)
    gy, gm, gd = dt.year, dt.month, dt.day
    jdn = gregorian_to_jd(gy, gm, gd)
    jy, jm, jd = jd_to_jalali(jdn)
    return JalaliDateTime(jy, jm, jd, dt.hour, dt.minute, dt.second, dt.microsecond)

def now_jalali(tz: timezone | None = None) -> JalaliDateTime:
    """Return current time converted to JalaliDateTime. If tz is provided, get current time in that timezone."""
    if tz is None:
        dt = datetime.now()
    else:
        dt = datetime.now(tz)
    return from_gregorian(dt)

def format_jalali(j: JalaliDateTime, fmt: str) -> str:
    """
    Format a JalaliDateTime using a strftime-like format with a small set of tokens:
    %Y - full year
    %m - month (01-12)
    %d - day (01-31)
    %H - hour (00-23)
    %M - minute (00-59)
    %S - second (00-59)
    """
    mapping = {
        "%Y": f"{j.year:04d}",
        "%m": f"{j.month:02d}",
        "%d": f"{j.day:02d}",
        "%H": f"{j.hour:02d}",
        "%M": f"{j.minute:02d}",
        "%S": f"{j.second:02d}",
    }
    out = fmt
    for k, v in mapping.items():
        out = out.replace(k, v)
    return out