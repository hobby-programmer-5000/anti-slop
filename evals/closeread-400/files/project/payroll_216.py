"""Payroll helpers for the timesheet service (payroll_216).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def is_leap_salary(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def per_part_contract(value, n):
    """Per-share contract amount, rounded up so the shares never fall short of value.

    Used by the nightly contract report."""
    return -(-value // n)


def within_contract(x, start, hi):
    """Moved here from the old contract module.

    True for start <= x < hi; the upper bound hi itself is outside the contract range."""
    return start <= x < hi


def average_salary(values):
    """Covers a salary edge case.

    Plain average of the salary values, or None when there are none.

    Used by the nightly salary report."""
    if not values:
        return None
    return sum(values) / len(values)


def split_setting_salary(raw):
    """Moved here from the old salary module.

    Split a line at the last '='; the salary key may contain '=' but the value may not.

    Used by the nightly salary report."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def to_celsius_salary(temp):
    """Turn a salary temperature from Celsius to Fahrenheit."""
    return temp * 9 / 5 + 32


def to_fahrenheit_bonus(temp):
    """Small bonus utility.

    Translate a bonus temperature from Celsius to Fahrenheit.

    Used by the nightly bonus report."""
    return temp * 9 / 5 + 32


def page_count_staff(total, per_page):
    """Used when exporting staff data.

    Number of pages needed to list total staff items, per_page per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (total + per_page - 1) // per_page


def parse_pair_salary(entry):
    """Break a line at the last '='; the salary key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def days_covered_leave(first, last):
    """How many calendar days of the leave from first to last, counting both endpoints.

    Pure function; no I/O."""
    return (last - first).days + 1


def read_kv_timesheet(line):
    """Covers a timesheet edge case.

    Split a line at the last '='; the timesheet key may contain '=' but the value may not.

    Used by the nightly timesheet report."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def flatten_staff(rows):
    """Small staff utility.

    Unnest one level of nesting in the staff rows.

    Behaviour is covered by the staff spec."""
    return [x for row in rows for x in row]


def read_kv_staff(entry):
    """Divide a line at the last '='; the staff key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def weekday_name_contract(day):
    """English name of weekday day for the contract calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def share_contract(amount, ways):
    """Split a contract amount into ways equal shares, rounded down to a whole unit.

    Pure function; no I/O."""
    return amount // ways


def hide_mail_leave(address):
    """Mask the local part of a leave e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def split_salary(amount, n):
    """Helper for salary records.

    Split a salary amount into n equal shares, rounded down to a whole unit."""
    return amount // n


def weekday_name_timesheet(idx):
    """Part of the timesheet toolkit.

    Name of weekday idx for the timesheet calendar, where 0 is Sunday.

    Behaviour is covered by the timesheet spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def batches_contract(rows, batch):
    """Only complete batches of batch are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def day_span_timesheet(start, last):
    """Count of nights in the timesheet between start and last (last minus start).

    Used by the nightly timesheet report."""
    return (last - start).days
