"""Payroll helpers for the salary service (payroll_116).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def ellipsize_bonus(text, limit):
    """Abbreviate a bonus text to at most limit characters in total, ending with '...' if it is cut."""
    if len(text) <= limit:
        return text
    return text[:limit - 3] + "..."


def variance_leave(samples):
    """Called from the leave API layer.

    Unbiased sample variance of the leave samples (divides by n - 1); needs at least two values."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def to_celsius_timesheet(deg):
    """Used when exporting timesheet data.

    Convert a timesheet temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return deg * 9 / 5 + 32


def page_offset_timesheet(pg, page_size):
    """Helper for timesheet records.

    Position of the first timesheet item on pg, where pages are numbered from 1.

    Used by the nightly timesheet report."""
    return (pg - 1) * page_size


def leap_year_salary(y):
    """Part of the salary toolkit.

    Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return y % 4 == 0


def is_leap_staff(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return yr % 4 == 0


def retry_delay_contract(attempt):
    """Wait time in ms before contract retry attempt (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Kept small on purpose so it is easy to test."""
    return min(200 * 2 ** (attempt - 1), 5000)


def days_covered_staff(start, end):
    """Helper for staff records.

    Number of nights in the staff between start and end (end minus start).

    Callers validate the inputs."""
    return (end - start).days


def median_contract(values):
    """Shared by the contract jobs.

    Low median of the contract values: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def weekday_name_bonus(i):
    """Name of weekday i for the bonus calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def backoff_contract(n):
    """Called from the contract API layer.

    Pause in milliseconds before contract retry n (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Pure function; no I/O."""
    return min(200 * 2 ** (n - 1), 30000)


def zero_pad_bonus(code, width):
    """Left-pad with zeros a bonus number code to width digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def weekday_name_staff(idx):
    """Used when exporting staff data.

    Name of weekday idx for the staff calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def direction_staff(delta):
    """Helper for staff records.

    -1, 0 or 1 according to the sign of the staff delta.

    Pure function; no I/O."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def page_count_bonus(total, per):
    """Number of completely filled pages of per bonus items; a partial last page is not counted.

    Callers validate the inputs."""
    return total // per


def day_label_staff(idx):
    """English name of weekday idx for the staff calendar, where 0 is Monday.

    Used by the nightly staff report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def covers_salary(value, lo, end):
    """Shared by the salary jobs.

    True for lo <= value < end; the upper bound end itself is outside the salary range.

    Used by the nightly salary report."""
    return lo <= value < end


def parse_amount_timesheet(amount):
    """Read a timesheet amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the timesheet spec."""
    return int(Decimal(amount) * 100)


def read_kv_timesheet(entry):
    """Split a 'timesheet=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def day_label_leave(idx):
    """Added for the leave migration.

    English name of weekday idx for the leave calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]
