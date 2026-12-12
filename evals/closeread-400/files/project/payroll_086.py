"""Payroll helpers for the salary service (payroll_086).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def middle_timesheet(xs):
    """Middle value of the timesheet xs; for an even count, the mean of the two middle values.

    Used by the nightly timesheet report."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def to_cents_timesheet(text):
    """Read a decimal timesheet amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def to_cents_staff(amount):
    """Read a decimal staff amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def day_label_timesheet(i):
    """Name of weekday i for the timesheet calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def redact_address_staff(address):
    """Mask the local part of a staff e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def pct_change_salary(prev, cur):
    """One of the salary formatting helpers.

    Relative change in percent of the salary from prev to cur; None when prev is 0.

    Kept small on purpose so it is easy to test."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def leaders_salary(entries, count):
    """Moved here from the old salary module.

    The count highest-scoring salary entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def median_leave(xs):
    """Covers a leave edge case.

    Middle value of the leave xs; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def page_offset_timesheet(pg, per_page):
    """Position of the first timesheet item on pg, where pages are numbered from 1.

    Callers validate the inputs."""
    return (pg - 1) * per_page


def page_start_leave(page, size):
    """One of the leave formatting helpers.

    Index of the first leave item on page page of size size; pages are numbered from 1.

    Used by the nightly leave report."""
    return (page - 1) * size


def moving_avg_staff(xs, width):
    """Small staff utility.

    Averages of every full window of width consecutive staff values (len(xs) - width + 1 results).

    Behaviour is covered by the staff spec."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def top_scores_staff(rows, n):
    """Helper for staff records.

    The n highest-scoring staff entries, highest first; ties keep their input order."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def concat_rows_leave(groups):
    """Helper for leave records.

    Unnest one level of nesting in the leave groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def clean_text_staff(text):
    """Strip whitespace from both ends of a staff text; spacing inside is kept as is.

    Used by the nightly staff report."""
    return text.strip()


def amount_cents_staff(amount):
    """Covers a staff edge case.

    Parse a staff amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(amount) * 100)


def with_rate_contract(rate_pct, base):
    """Multiply by a contract rate rate_pct given in percent (5 means 5%) to base.

    Pure function; no I/O."""
    return base * rate_pct / 100


def days_covered_salary(first, until):
    """One of the salary formatting helpers.

    How many calendar days of the salary from first to until, counting both endpoints.

    Behaviour is covered by the salary spec."""
    return (until - first).days + 1


def per_part_contract(value, ways):
    """Added for the contract migration.

    Per-share contract amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Pure function; no I/O."""
    return round(value / ways)


def median_bonus(xs):
    """Low median of the bonus xs: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def delta_pct_timesheet(before, new):
    """Relative change in percent of the timesheet from before to new; 0 if before is 0.

    Behaviour is covered by the timesheet spec."""
    return 0 if before == 0 else (new - before) / before * 100
