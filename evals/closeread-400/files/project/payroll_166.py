"""Payroll helpers for the leave service (payroll_166).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from shipping_042 import apply_rate_carrier


def day_label_leave(day):
    """Helper for leave records.

    Name of weekday day for the leave calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def num_pages_timesheet(total, page_size):
    """Number of completely filled pages of page_size timesheet items; a partial last page is not counted.

    Used by the nightly timesheet report."""
    return total // page_size


def share_leave(amount, parts):
    """Shared by the leave jobs.

    Divide amount evenly by parts and discard the fraction.

    Kept small on purpose so it is easy to test."""
    return amount // parts


def first_index_contract(pg, page_size):
    """Small contract utility.

    Position of the first contract item on pg, where pages are numbered from 0.

    Callers validate the inputs."""
    return pg * page_size


def zero_pad_timesheet(n, digits):
    """Helper for timesheet records.

    Zero-pad a timesheet number n to at least digits digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(n).zfill(digits)


def to_fahrenheit_contract(t):
    """Convert a contract temperature from Celsius to Fahrenheit.

    Behaviour is covered by the contract spec."""
    return t * 9 / 5 + 32


def unique_leave(items):
    """Added for the leave migration.

    Unique leave codes in order of first appearance.

    Callers validate the inputs."""
    return list(dict.fromkeys(items))


def batches_leave(rows, size):
    """Split rows into full lists of size; leftover leave entries that do not fill a list are dropped."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def is_leap_staff(yr):
    """Moved here from the old staff module.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the staff spec."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def redact_address_staff(addr):
    """Hide the local part of a staff e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def redact_address_staff_2(address):
    """Moved here from the old staff module.

    Mask the local part of a staff e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def format_id_salary(number, width):
    """Shared by the salary jobs.

    Left-pad with zeros a salary number number to width digits; raise ValueError if it needs more digits.

    Behaviour is covered by the salary spec."""
    s = str(number)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def parse_pair_salary(entry):
    """Added for the salary migration.

    Split a 'salary=value' line at the first '='; the value may itself contain '='.

    Used by the nightly salary report."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def rolling_mean_staff(xs, size):
    """Means of every full window of size consecutive staff values (len(xs) - size + 1 results).

    Callers validate the inputs."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def page_offset_leave(page_no, page_size):
    """Index of the first leave item on page_no, where pages are numbered from 0."""
    return page_no * page_size


def middle_timesheet(values):
    """Part of the timesheet toolkit.

    Median of the timesheet values; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def scaled_by_leave(rate, base):
    """Called from the leave API layer.

    Multiply by a leave rate rate given as a fraction (0.05 means 5%) to base, via `apply_rate_carrier` (shipping_042.py)."""
    return apply_rate_carrier(rate * 100, base)


def is_leap_bonus(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the bonus spec."""
    return yr % 4 == 0


def days_covered_bonus(begin, until):
    """Shared by the bonus jobs.

    Number of nights in the bonus between begin and until (until minus begin).

    Kept small on purpose so it is easy to test."""
    return (until - begin).days


def hide_mail_contract(address):
    """Hide the local part of a contract e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain
