from datetime import datetime
from persian_calendar import from_gregorian, format_jalali

def test_known_date():
    # Known mapping: Gregorian 2021-03-21 -> Jalali 1400-01-01
    dt = datetime(2021, 3, 21, 12, 0, 0)
    j = from_gregorian(dt)
    assert j.year == 1400
    assert j.month == 1
    assert j.day == 1
    assert format_jalali(j, "%Y/%m/%d") == "1400/01/01"