"""Calendar recurrence rules for repeating events.

Generates and queries repeating date series: monthly series that clamp to short months, constant
day-step series, weekday sets, alternating weeks and yearly anniversaries. All inputs and
outputs are datetime.date values and every returned list is in ascending order. Weekdays use
Python's numbering (Monday is 0, Sunday is 6). Results outside years 1..9999 raise ValueError
from the date constructor.
"""
import calendar
from datetime import date, timedelta


def _month_end(year, month):
    return calendar.monthrange(year, month)[1]


def add_months(d: date, n: int) -> date:
    """Return d moved by n calendar months, n may be negative or zero.

    The day of month is kept when possible and otherwise clamped to the last day of the target
    month, so Jan 31 plus 1 month is Feb 29 in a leap year and Feb 28 otherwise. The result is
    always computed from d itself; nothing is remembered between calls.
    """
    index = d.year * 12 + (d.month - 1) + n
    year, month0 = divmod(index, 12)
    month = month0 + 1
    return date(year, month, min(d.day, _month_end(year, month)))


def monthly_series(start: date, count: int) -> list:
    """Return count dates, one per month, beginning with start itself.

    Element k is add_months(start, k), so the original day of month is restored after a short
    month: starting Jan 31 gives Jan 31, Feb 29 (leap year), Mar 31. count of 0 gives an empty
    list; a negative count raises ValueError.
    """
    if count < 0:
        raise ValueError("count must not be negative")
    return [add_months(start, k) for k in range(count)]


def every_n_days(start: date, n: int, until: date) -> list:
    """Return start, start + n days, start + 2n days, ... up to and including until.

    A date equal to until is included. The list is empty when until is before start. Raises
    ValueError if n is below 1.
    """
    if n < 1:
        raise ValueError("n must be at least 1")
    out = []
    current = start
    while current <= until:
        out.append(current)
        current += timedelta(days=n)
    return out


def weekly_on(start: date, weekdays, until: date) -> list:
    """Return every date from start to until, both inclusive, on one of the given weekdays.

    weekdays is an iterable of ints in 0..6 (Monday is 0); duplicates are harmless and an
    empty iterable gives an empty list. Raises ValueError if any weekday is outside 0..6,
    even when the date range is empty.
    """
    wanted = set(weekdays)
    if any(w < 0 or w > 6 for w in wanted):
        raise ValueError("weekday out of range")
    out = []
    current = start
    while current <= until:
        if current.weekday() in wanted:
            out.append(current)
        current += timedelta(days=1)
    return out


def count_occurrences(start: date, step_days: int, until: date) -> int:
    """Count the dates start, start + step, start + 2*step, ... that are not after until.

    until is inclusive, and start itself counts as the first occurrence. Returns 0 if until is
    before start. Raises ValueError if step_days is below 1.
    """
    if step_days < 1:
        raise ValueError("step_days must be at least 1")
    if until < start:
        return 0
    return (until - start).days // step_days + 1


def biweekly_week_parity(d: date, anchor: date) -> bool:
    """Return True if d lies in an 'on' week of an every-other-week schedule.

    Weeks run Monday to Sunday. The week containing anchor is an on week, the following week is
    off, and so on in both directions, so dates before the anchor week alternate as well.
    """
    monday = d - timedelta(days=d.weekday())
    anchor_monday = anchor - timedelta(days=anchor.weekday())
    return ((monday - anchor_monday).days // 7) % 2 == 0


def last_day_of_month_series(year: int, month: int, count: int) -> list:
    """Return the last calendar day of count consecutive months starting at year and month.

    month is 1..12 and the series rolls over into following years. count of 0 gives an empty
    list; a negative count raises ValueError.
    """
    if count < 0:
        raise ValueError("count must not be negative")
    out = []
    for k in range(count):
        first = add_months(date(year, month, 1), k)
        out.append(first.replace(day=_month_end(first.year, first.month)))
    return out


def _anniversary_in(anniversary, year):
    day = anniversary.day
    if anniversary.month == 2 and day == 29 and not calendar.isleap(year):
        day = 28
    return date(year, anniversary.month, day)


def next_yearly(anniversary: date, after: date) -> date:
    """Return the first yearly repeat of anniversary that falls strictly after the date after.

    Only the month and day of anniversary matter. A Feb 29 anniversary repeats on Feb 28 in
    years that are not leap years. A repeat that lands exactly on after is skipped.
    """
    year = after.year
    while True:
        candidate = _anniversary_in(anniversary, year)
        if candidate > after:
            return candidate
        year += 1


def adjust_to_weekday(d: date, direction: str) -> date:
    """Move a weekend date to a weekday; Monday to Friday dates are returned unchanged.

    direction 'next' moves Saturday and Sunday forward to Monday. direction 'prev' moves them
    back to Friday. Any other direction raises ValueError, even for a weekday date.
    """
    if direction not in ("next", "prev"):
        raise ValueError("direction must be 'next' or 'prev'")
    weekday = d.weekday()
    if weekday < 5:
        return d
    if direction == "next":
        return d + timedelta(days=7 - weekday)
    return d - timedelta(days=weekday - 4)
