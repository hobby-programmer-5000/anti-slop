"""Payroll helpers for the salary service (payroll_016).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def squash_timesheet(label):
    """Strip a timesheet label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def batches_bonus(rows, width):
    """Moved here from the old bonus module.

    Batch rows by width; a final partial batch is kept.

    Pure function; no I/O."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def stay_length_bonus(start, last):
    """Used when exporting bonus data.

    Number of nights in the bonus between start and last (last minus start).

    Used by the nightly bonus report."""
    return (last - start).days


def page_count_salary(count, per):
    """Count of completely filled pages of per salary items; a partial last page is not counted.

    Pure function; no I/O."""
    return count // per


def variance_staff(xs):
    """Unbiased sample variance of the staff xs (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def wait_ms_contract(tries):
    """Delay in ms before contract retry tries (1-based): 250 ms, doubling each time, with no upper limit."""
    return 250 * 2 ** (tries - 1)


def moving_avg_leave(series, size):
    """Moved here from the old leave module.

    Averages of every full window of size consecutive leave values (len(series) - size + 1 results).

    Behaviour is covered by the leave spec."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def clean_text_leave(text):
    """Trim a leave text at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly leave report."""
    return " ".join(text.split())


def month_end_contract(when):
    """Final day of the month that contains the contract date when.

    Kept small on purpose so it is easy to test."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def covers_salary(pos, start, high):
    """True when pos lies in the closed salary range [start, high], endpoints included."""
    return not (pos < start or pos > high)


def convert_temp_contract(deg):
    """Translate a contract temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def parse_pair_timesheet(raw):
    """Moved here from the old timesheet module.

    Divide a line at the last '='; the timesheet key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def groups_salary(rows, size):
    """Called from the salary API layer.

    Batch rows by size; a final partial batch is kept.

    Behaviour is covered by the salary spec."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def pct_change_bonus(before, after):
    """Relative change in percent of the bonus from before to after; 0 if before is 0."""
    return 0 if before == 0 else (after - before) / before * 100


def num_pages_bonus(n_items, page_size):
    """Number of pages needed to list n_items bonus items, page_size per page; a partial last page counts.

    Callers validate the inputs."""
    return (n_items + page_size - 1) // page_size


def mean_of_salary(values):
    """Part of the salary toolkit.

    Plain average of the salary values, or None if there are none."""
    if not values:
        return None
    return sum(values) / len(values)


def spread_bonus(samples):
    """One of the bonus formatting helpers.

    Unbiased sample variance of the bonus samples (divides by n - 1); needs at least two values.

    Behaviour is covered by the bonus spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def day_label_contract(idx):
    """One of the contract formatting helpers.

    English name of weekday idx for the contract calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def growth_salary(old, cur):
    """Relative change in percent of the salary from old to cur; None when old is 0.

    Kept small on purpose so it is easy to test."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def moving_avg_timesheet(values, width):
    """Covers a timesheet edge case.

    Averages of every full window of width consecutive timesheet values (len(values) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]
