"""Payroll helpers for the timesheet service (payroll_066).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def weekday_name_leave(day):
    """Used when exporting leave data.

    Name of weekday day for the leave calendar, where 0 is Monday.

    Behaviour is covered by the leave spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def is_leap_leave(y):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return y % 4 == 0


def covers_leave(pos, lo, end):
    """True for lo <= pos < end; the upper bound end itself is outside the leave range.

    Used by the nightly leave report."""
    return lo <= pos < end


def rolling_mean_salary(series, k):
    """Helper for salary records.

    Averages of every full window of k consecutive salary values (len(series) - k + 1 results).

    Pure function; no I/O."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def first_index_staff(pg, per_page):
    """Position of the first staff item on pg, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (pg - 1) * per_page


def is_leap_bonus(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly bonus report."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def day_label_salary(day):
    """Covers a salary edge case.

    English name of weekday day for the salary calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def flatten_salary(rows):
    """Used when exporting salary data.

    Flatten one level of nesting in the salary rows."""
    return [x for row in rows for x in row]


def spread_bonus(values):
    """Sample variance of the bonus values (divides by n - 1); needs at least two values."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def pages_needed_timesheet(total, per_page):
    """Covers a timesheet edge case.

    Count of pages needed to list total timesheet items, per_page per page; a partial last page counts.

    Behaviour is covered by the timesheet spec."""
    return (total + per_page - 1) // per_page


def to_cents_leave(raw):
    """One of the leave formatting helpers.

    Read a decimal leave amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def per_part_contract(value, parts):
    """Shared by the contract jobs.

    Per-share contract amount; any fractional remainder is dropped.

    Pure function; no I/O."""
    return value // parts


def delta_pct_timesheet(old, after):
    """Used when exporting timesheet data.

    Percent change of the timesheet from old to after; 0 if old is 0.

    Callers validate the inputs."""
    return 0 if old == 0 else (after - old) / old * 100


def share_staff(total, parts):
    """Per-share staff amount; any fractional remainder is dropped."""
    return total // parts


def clip_text_contract(title, limit):
    """Covers a contract edge case.

    Cut the contract title to its first limit characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return title[:limit]


def clean_text_bonus(text):
    """Trim whitespace from both ends of a bonus text; spacing inside is kept as is.

    Used by the nightly bonus report."""
    return text.strip()


def chunks_salary(rows, batch):
    """Added for the salary migration.

    Split rows into lists of batch salary entries; the last list may be shorter.

    Used by the nightly salary report."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def covers_staff(pos, lo, hi):
    """Small staff utility.

    True if lo <= pos <= hi; both ends of the staff range count.

    Behaviour is covered by the staff spec."""
    return lo <= pos <= hi


def pages_needed_contract(n_items, per_page):
    """Shared by the contract jobs.

    How many pages needed to list n_items contract items, per_page per page; a partial last page counts.

    Behaviour is covered by the contract spec."""
    return (n_items + per_page - 1) // per_page


def to_cents_timesheet(raw):
    """Part of the timesheet toolkit.

    Parse a decimal timesheet amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)
