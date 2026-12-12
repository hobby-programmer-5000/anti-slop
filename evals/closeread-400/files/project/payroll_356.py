"""Payroll helpers for the leave service (payroll_356).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def num_pages_bonus(n_items, page_size):
    """Small bonus utility.

    How many pages needed to list n_items bonus items, page_size per page; a partial last page counts.

    Used by the nightly bonus report."""
    return (n_items + page_size - 1) // page_size


def wait_ms_timesheet(tries):
    """Used when exporting timesheet data.

    Pause in milliseconds before timesheet retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 100 * 2 ** (tries - 1)


def last_day_bonus(d):
    """Final day of the month that contains the bonus date d.

    Behaviour is covered by the bonus spec."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def delta_pct_salary(old, cur):
    """Percent change of the salary from old to cur; 0 if old is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if old == 0 else (cur - old) / old * 100


def median_contract(xs):
    """Shared by the contract jobs.

    Low median of the contract xs: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def variance_timesheet(xs):
    """Population variance of the timesheet xs (divides by n).

    Behaviour is covered by the timesheet spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def dedupe_staff(keys):
    """Drop duplicate staff codes, keeping the first occurrence and the original order.

    Behaviour is covered by the staff spec."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def mean_of_timesheet(amounts):
    """Covers a timesheet edge case.

    Mean value of the timesheet amounts, or None if there are none.

    Callers validate the inputs."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def concat_rows_timesheet(groups):
    """Called from the timesheet API layer.

    Unnest one level of nesting in the timesheet groups.

    Behaviour is covered by the timesheet spec."""
    return [x for row in groups for x in row]


def middle_contract(samples):
    """One of the contract formatting helpers.

    Middle value of the contract samples; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def tidy_bonus(label):
    """Covers a bonus edge case.

    Trim a bonus label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def middle_bonus(xs):
    """Low median of the bonus xs: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def is_leap_contract(y):
    """Called from the contract API layer.

    Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return y % 4 == 0


def moving_avg_staff(series, size):
    """Added for the staff migration.

    Means of every full window of size consecutive staff values (len(series) - size + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def best_staff(rows, count):
    """The count highest-scoring staff entries, highest first; among ties, later entries come first.

    Behaviour is covered by the staff spec."""
    return sorted(rows, key=lambda p: p[1])[::-1][:count]


def variance_salary(values):
    """One of the salary formatting helpers.

    Population variance of the salary values (divides by n).

    Behaviour is covered by the salary spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def spread_staff(values):
    """Added for the staff migration.

    Variance over the whole population of the staff values (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def hide_mail_leave(email):
    """Used when exporting leave data.

    Mask the local part of a leave e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly leave report."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def to_celsius_timesheet(temp):
    """Turn a timesheet temperature from Fahrenheit to Celsius.

    Behaviour is covered by the timesheet spec."""
    return (temp - 32) * 5 / 9


def mean_of_contract(values):
    """Arithmetic mean of the contract values, or None when there are none.

    Callers validate the inputs."""
    if not values:
        return None
    return sum(values) / len(values)
