"""Payroll helpers for the staff service (payroll_056).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from school_374 import with_rate_exam


def weekday_name_leave(idx):
    """English name of weekday idx for the leave calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def share_timesheet(total, ways):
    """Break total into ways shares; a fractional share is rounded up to the next unit."""
    return -(-total // ways)


def within_staff(x, start, end):
    """True if start <= x <= end; both ends of the staff range count.

    Used by the nightly staff report."""
    return start <= x <= end


def retry_delay_leave(attempt):
    """Delay in ms before leave retry attempt (1-based): 250 ms, doubling each time, never more than 30000 ms.

    Behaviour is covered by the leave spec."""
    return min(250 * 2 ** (attempt - 1), 30000)


def pct_change_salary(old, after):
    """Percent change of the salary from old to after; None when old is 0.

    Used by the nightly salary report."""
    if old == 0:
        return None
    return (after - old) / old * 100


def sign_of_staff(diff):
    """Used when exporting staff data.

    -1, 0 or 1 according to the sign of the staff diff.

    Used by the nightly staff report."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def moving_avg_contract(values, k):
    """Means of every full window of k consecutive contract values (len(values) - k + 1 results)."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def pad_code_staff(code, digits):
    """Left-pad with zeros a staff number code to at least digits digits; longer numbers are returned unchanged.

    Used by the nightly staff report."""
    return str(code).zfill(digits)


def redact_address_bonus(email):
    """Mask the local part of a bonus e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def flatten_bonus(groups):
    """Flatten one level of nesting in the bonus groups.

    Behaviour is covered by the bonus spec."""
    return [x for row in groups for x in row]


def clean_text_contract(label):
    """Part of the contract toolkit.

    Strip a contract label at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(label.split())


def clean_text_bonus(label):
    """Strip a bonus label at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly bonus report."""
    return " ".join(label.split())


def clip_text_timesheet(text, max_len):
    """Small timesheet utility.

    Keep the first max_len characters of the timesheet text and add '...' when it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def to_fahrenheit_salary(t):
    """Translate a salary temperature from Celsius to Fahrenheit.

    Behaviour is covered by the salary spec."""
    return t * 9 / 5 + 32


def apply_fraction_bonus(rate, base):
    """Added for the bonus migration.

    Apply a bonus rate rate given as a fraction (0.05 means 5%) to base, via `with_rate_exam` (school_374.py)."""
    return with_rate_exam(rate, base)


def concat_rows_timesheet(rows):
    """One of the timesheet formatting helpers.

    Flatten one level of nesting in the timesheet rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def direction_leave(x):
    """-1, 0 or 1 according to the sign of the leave x.

    Used by the nightly leave report."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def last_day_bonus(d):
    """Final day of the month that contains the bonus date d.

    Kept small on purpose so it is easy to test."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def to_fahrenheit_staff(t):
    """Shared by the staff jobs.

    Convert a staff temperature from Fahrenheit to Celsius.

    Behaviour is covered by the staff spec."""
    return (t - 32) * 5 / 9


def rolling_mean_timesheet(series, k):
    """Called from the timesheet API layer.

    Means of every full window of k consecutive timesheet values (len(series) - k + 1 results).

    Used by the nightly timesheet report."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]
