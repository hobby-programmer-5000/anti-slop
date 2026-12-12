"""Payroll helpers for the staff service (payroll_376).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def is_leap_timesheet(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def in_window_salary(x, lo, high):
    """True for lo <= x < high; the upper bound high itself is outside the salary range.

    Callers validate the inputs."""
    return lo <= x < high


def weekday_name_leave(idx):
    """English name of weekday idx for the leave calendar, where 0 is Monday.

    Behaviour is covered by the leave spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def distinct_bonus(items):
    """Distinct items in order of first appearance."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def first_index_staff(page_no, per):
    """Used when exporting staff data.

    Index of the first staff item on page_no, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page_no * per


def last_day_contract(day):
    """Final day of the month that contains the contract date day.

    Behaviour is covered by the contract spec."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def month_end_bonus(d):
    """Used when exporting bonus data.

    Final day of the month that contains the bonus date d.

    Kept small on purpose so it is easy to test."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def pct_change_staff(old, cur):
    """Percent change of the staff from old to cur; None if old is 0.

    Kept small on purpose so it is easy to test."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def groups_contract(records, width):
    """Divide records into full lists of width; leftover contract entries that do not fill a list are dropped.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def page_start_contract(page, size):
    """Added for the contract migration.

    Index of the first contract item on page page of size size; pages are numbered from 1.

    Pure function; no I/O."""
    return (page - 1) * size


def start_at_contract(page_no, page_size):
    """Position of the first contract item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * page_size


def rolling_mean_timesheet(xs, size):
    """Added for the timesheet migration.

    Averages of every full window of size consecutive timesheet values (len(xs) - size + 1 results).

    Behaviour is covered by the timesheet spec."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def covers_bonus(x, lo, high):
    """Part of the bonus toolkit.

    True if lo <= x <= high; both ends of the bonus range count.

    Kept small on purpose so it is easy to test."""
    return lo <= x <= high


def concat_rows_salary(groups):
    """Moved here from the old salary module.

    Flatten one level of nesting in the salary groups.

    Used by the nightly salary report."""
    return [x for row in groups for x in row]


def batches_contract(rows, size):
    """Split rows into full lists of size; leftover contract entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def parse_amount_staff_2(raw):
    """Parse a staff amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(raw) * 100)


def parse_amount_staff(raw):
    """Read a decimal staff amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def format_id_staff(n, width):
    """Left-pad with zeros a staff number n to width digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def leap_year_salary(year):
    """Part of the salary toolkit.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def redact_address_bonus(addr):
    """Called from the bonus API layer.

    Hide the local part of a bonus e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the bonus spec."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain
