"""Public-holiday date rules and business-day arithmetic.

Holidays are computed from rules (nth weekday of a month, last weekday of a month, the Gregorian
Easter computus, weekend observance shifts) rather than stored tables. Weekdays use Python's
numbering: Monday is 0 and Sunday is 6. Business days are Monday to Friday that are not in a
caller-supplied collection of holiday dates. All dates are datetime.date values.
"""
import calendar
from datetime import date, timedelta


def nth_weekday(year: int, month: int, weekday: int, n: int) -> date:
    """Return the date of the n-th given weekday in a month, counting from 1.

    weekday is 0 for Monday through 6 for Sunday. nth_weekday(2024, 11, 3, 4) is the fourth
    Thursday of November 2024. Raises ValueError if weekday is outside 0..6, n is below 1, or
    the month has fewer than n such weekdays (n is 5 and the weekday occurs only four times).
    """
    if weekday < 0 or weekday > 6 or n < 1:
        raise ValueError("bad weekday or n")
    first = date(year, month, 1)
    day = 1 + (weekday - first.weekday()) % 7 + 7 * (n - 1)
    if day > calendar.monthrange(year, month)[1]:
        raise ValueError("month has no such occurrence")
    return date(year, month, day)


def last_weekday(year: int, month: int, weekday: int) -> date:
    """Return the date of the final given weekday in a month.

    weekday is 0 for Monday through 6 for Sunday. If the month ends on that weekday, the last
    day of the month is returned. Raises ValueError if weekday is outside 0..6.
    """
    if weekday < 0 or weekday > 6:
        raise ValueError("bad weekday")
    last = date(year, month, calendar.monthrange(year, month)[1])
    return last - timedelta(days=(last.weekday() - weekday) % 7)


def easter_sunday(year: int) -> date:
    """Return Gregorian Easter Sunday for year using the anonymous Gregorian algorithm.

    Valid for 1583 through 9999 inclusive; any other year raises ValueError. Examples:
    2024 gives March 31 and 2025 gives April 20.
    """
    if year < 1583 or year > 9999:
        raise ValueError("year outside Gregorian range")
    a = year % 19
    b, c = divmod(year, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = (h + l - 7 * m + 114) % 31 + 1
    return date(year, month, day)


def christian_dates(year: int) -> dict:
    """Return a dict of movable feasts derived from Easter Sunday of year.

    Keys and offsets from Easter Sunday: 'good_friday' is 2 days before, 'easter_monday' is 1
    day after, 'ascension' is 39 days after (a Thursday, the fortieth day when Easter itself
    counts as day 1) and 'pentecost' is 49 days after. Year limits follow easter_sunday.
    """
    easter = easter_sunday(year)
    return {
        "good_friday": easter - timedelta(days=2),
        "easter_monday": easter + timedelta(days=1),
        "ascension": easter + timedelta(days=39),
        "pentecost": easter + timedelta(days=49),
    }


def observed_date(d: date) -> date:
    """Return the weekday on which a same-date-each-year holiday is observed.

    A holiday on Saturday is observed the preceding Friday and one on Sunday the following
    Monday. A holiday on Monday to Friday is observed on its own date. The result may fall in
    a different month or year than d.
    """
    weekday = d.weekday()
    if weekday == 5:
        return d + timedelta(days=2)
    if weekday == 6:
        return d + timedelta(days=1)
    return d


def is_business_day(d: date, holidays) -> bool:
    """Return True if d is Monday to Friday and d is not in holidays.

    holidays is any collection supporting the 'in' operator and may be empty.
    """
    return d.weekday() < 5 and d not in holidays


def add_business_days(start: date, n: int, holidays) -> date:
    """Move n business days from start; n may be negative.

    Only days that pass is_business_day are counted, and start itself is never counted. With
    n equal to 0 the result is start unchanged, even if start is a weekend or holiday. A
    positive n moves forward and a negative n moves backward.
    """
    if n == 0:
        return start
    step = timedelta(days=1 if n > 0 else -1)
    remaining = abs(n)
    current = start
    while remaining:
        current += step
        if is_business_day(current, holidays):
            remaining -= 1
    return current


def business_days_between(start: date, end: date, holidays) -> int:
    """Count business days in the half-open range [start, end).

    start is included and end is excluded, so equal dates give 0. If end is before start the
    result is the negative of the count for [end, start), which keeps the function
    antisymmetric: f(a, b) == -f(b, a).
    """
    if end < start:
        return -business_days_between(end, start, holidays)
    count = 0
    current = start
    while current < end:
        if is_business_day(current, holidays):
            count += 1
        current += timedelta(days=1)
    return count


def us_holidays(year: int) -> list:
    """Return the sorted list of observed US federal-style holiday dates for year.

    Eight entries: New Year's Day (Jan 1, observed), Martin Luther King Jr. Day (third Monday
    of January), Presidents' Day (third Monday of February), Memorial Day (last Monday of
    May), Independence Day (Jul 4, observed), Labor Day (first Monday of September),
    Thanksgiving (fourth Thursday of November) and Christmas (Dec 25, observed). Because of
    weekend observance, New Year's Day can be Dec 31 of the previous year.
    """
    dates = [
        observed_date(date(year, 1, 1)),
        nth_weekday(year, 1, 0, 3),
        nth_weekday(year, 2, 0, 3),
        last_weekday(year, 5, 0),
        observed_date(date(year, 7, 4)),
        nth_weekday(year, 9, 0, 1),
        nth_weekday(year, 11, 3, 4),
        observed_date(date(year, 12, 25)),
    ]
    return sorted(dates)
