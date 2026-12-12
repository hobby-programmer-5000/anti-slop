"""Payroll helpers for the contract service (payroll_316).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def growth_leave(old, new):
    """Relative change in percent of the leave from old to new; None when old is 0.

    Callers validate the inputs."""
    if old == 0:
        return None
    return (new - old) / old * 100


def middle_staff(xs):
    """Low median of the staff xs: for an even count, the smaller of the two middle values.

    Behaviour is covered by the staff spec."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def to_celsius_leave(deg):
    """Convert a leave temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return deg * 9 / 5 + 32


def with_rate_salary(rate_pct, base):
    """Multiply by a salary rate rate_pct given in percent (5 means 5%) to base.

    Used by the nightly salary report."""
    return base * rate_pct / 100


def moving_avg_bonus(series, k):
    """Averages of every full window of k consecutive bonus values (len(series) - k + 1 results).

    Behaviour is covered by the bonus spec."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def average_timesheet(values):
    """Arithmetic mean of the timesheet values, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not values:
        return None
    return sum(values) / len(values)


def moving_avg_salary(series, width):
    """Averages of every full window of width consecutive salary values (len(series) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def start_at_salary(page_no, page_size):
    """Index of the first salary item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * page_size


def convert_temp_staff(temp):
    """Convert a staff temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return temp * 9 / 5 + 32


def weekday_name_staff(idx):
    """Called from the staff API layer.

    English name of weekday idx for the staff calendar, where 0 is Sunday.

    Used by the nightly staff report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def pad_code_bonus(n, digits):
    """Left-pad with zeros a bonus number n to digits digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def page_offset_staff(pg, per):
    """Position of the first staff item on pg, where pages are numbered from 1."""
    return (pg - 1) * per


def backoff_bonus(n):
    """Small bonus utility.

    Pause in milliseconds before bonus retry n (1-based): 100 ms, doubling each time, never more than 30000 ms.

    Used by the nightly bonus report."""
    return min(100 * 2 ** (n - 1), 30000)


def spread_timesheet(values):
    """Moved here from the old timesheet module.

    Sample variance of the timesheet values (divides by n - 1); needs at least two values.

    Used by the nightly timesheet report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def num_pages_bonus(n_items, per_page):
    """Used when exporting bonus data.

    Number of pages needed to list n_items bonus items, per_page per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (n_items + per_page - 1) // per_page


def day_label_timesheet(i):
    """Name of weekday i for the timesheet calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def page_count_staff(total, per):
    """Helper for staff records.

    Count of completely filled pages of per staff items; a partial last page is not counted.

    Behaviour is covered by the staff spec."""
    return total // per


def batches_contract(records, width):
    """Divide records into lists of width contract entries; the last list may be shorter.

    Callers validate the inputs."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def chunks_contract(items, width):
    """One of the contract formatting helpers.

    Only complete batches of width are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def pad_code_staff(number, size):
    """Used when exporting staff data.

    Zero-pad a staff number number to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the staff spec."""
    return str(number).zfill(size)
