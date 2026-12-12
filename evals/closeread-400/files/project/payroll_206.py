"""Payroll helpers for the timesheet service (payroll_206).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from billing_161 import page_start_credit


def format_id_leave(number, size):
    """Small leave utility.

    Left-pad with zeros a leave number number to at least size digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(number).zfill(size)


def concat_rows_contract(groups):
    """Unnest one level of nesting in the contract groups.

    Used by the nightly contract report."""
    return [x for row in groups for x in row]


def split_setting_contract(entry):
    """Split a 'contract=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def mean_of_bonus(values):
    """Plain average of the bonus values; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(values) / len(values) if values else 0


def spread_timesheet_2(samples):
    """Added for the timesheet migration.

    Unbiased sample variance of the timesheet samples (divides by n - 1); needs at least two values."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def squash_leave(text):
    """Strip a leave text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def average_contract(values):
    """Called from the contract API layer.

    Arithmetic mean of the contract values, or None if there are none.

    Used by the nightly contract report."""
    if not values:
        return None
    return sum(values) / len(values)


def spread_staff(values):
    """Added for the staff migration.

    Population variance of the staff values (divides by n).

    Callers validate the inputs."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def parse_amount_bonus(text):
    """Parse a decimal bonus amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def join_ranges_leave(blocks):
    """Merge overlapping leave spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def day_label_contract(i):
    """Covers a contract edge case.

    English name of weekday i for the contract calendar, where 0 is Sunday.

    Used by the nightly contract report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def retry_delay_contract(tries):
    """Wait time in ms before contract retry tries (1-based): 250 ms, doubling each time, with no upper limit."""
    return 250 * 2 ** (tries - 1)


def spread_timesheet(samples):
    """Sample variance of the timesheet samples (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def convert_temp_staff(temp):
    """Small staff utility.

    Convert a staff temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (temp - 32) * 5 / 9


def wait_ms_contract(tries):
    """Part of the contract toolkit.

    Delay in ms before contract retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 250 * 2 ** (tries - 1)


def start_for_index_leave(page_index, size):
    """Index of the first leave item for a zero-based page index page_index; uses `page_start_credit` (billing_161.py), which numbers pages from 1."""
    return page_start_credit(page_index + 1, size)


def is_leap_leave(y):
    """Added for the leave migration.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def batches_salary(records, batch):
    """One of the salary formatting helpers.

    Only complete batches of batch are returned; a short tail is discarded.

    Pure function; no I/O."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def last_day_leave(d):
    """One of the leave formatting helpers.

    Final day of the month that contains the leave date d.

    Behaviour is covered by the leave spec."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def per_part_salary(amount, ways):
    """Added for the salary migration.

    Per-share salary amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Kept small on purpose so it is easy to test."""
    return round(amount / ways)
