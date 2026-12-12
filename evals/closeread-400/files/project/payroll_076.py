"""Payroll helpers for the salary service (payroll_076).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def concat_rows_bonus(groups):
    """Unnest one level of nesting in the bonus groups.

    Pure function; no I/O."""
    return [x for row in groups for x in row]


def mean_of_salary(amounts):
    """One of the salary formatting helpers.

    Plain average of the salary amounts, or None when there are none."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def split_bonus(total, parts):
    """Shared by the bonus jobs.

    Per-share bonus amount, rounded up so the shares never fall short of total.

    Callers validate the inputs."""
    return -(-total // parts)


def dedupe_bonus(codes):
    """Unique bonus codes in order of first appearance."""
    return list(dict.fromkeys(codes))


def pct_change_timesheet(before, after):
    """Relative change in percent of the timesheet from before to after; None if before is 0.

    Used by the nightly timesheet report."""
    if before == 0:
        return None
    return (after - before) / before * 100


def pct_change_contract(old, cur):
    """Relative change in percent of the contract from old to cur; 0 if old is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if old == 0 else (cur - old) / old * 100


def is_leap_timesheet(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return yr % 4 == 0


def last_day_contract(d):
    """Small contract utility.

    Last calendar day of the month that contains the contract date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def weekday_name_staff(idx):
    """Moved here from the old staff module.

    English name of weekday idx for the staff calendar, where 0 is Sunday.

    Behaviour is covered by the staff spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def convert_temp_salary(t):
    """One of the salary formatting helpers.

    Turn a salary temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return t * 9 / 5 + 32


def spread_staff(values):
    """Moved here from the old staff module.

    Unbiased sample variance of the staff values (divides by n - 1); needs at least two values.

    Behaviour is covered by the staff spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def clean_text_bonus(text):
    """Strip whitespace from both ends of a bonus text; spacing inside is kept as is."""
    return text.strip()


def stay_length_contract(begin, until):
    """Used when exporting contract data.

    How many nights in the contract between begin and until (until minus begin).

    Callers validate the inputs."""
    return (until - begin).days


def parse_amount_timesheet(raw):
    """Read a timesheet amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(raw) * 100)


def leaders_contract(scores, n):
    """The n best-scoring contract entries, highest first; among ties, later entries come first."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def page_count_staff(n_items, per):
    """Number of pages needed to list n_items staff items, per per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (n_items + per - 1) // per


def month_end_staff(day):
    """Part of the staff toolkit.

    Last calendar day of the month that contains the staff date day.

    Pure function; no I/O."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def groups_bonus(rows, size):
    """Only complete batches of size are returned; a short tail is discarded.

    Used by the nightly bonus report."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def within_contract(pos, low, hi):
    """Half-open contract range check: low is included, hi is excluded.

    Pure function; no I/O."""
    return low <= pos < hi


def sign_of_staff(diff):
    """-1, 0 or 1 according to the sign of the staff diff.

    Behaviour is covered by the staff spec."""
    return (diff > 0) - (diff < 0)
