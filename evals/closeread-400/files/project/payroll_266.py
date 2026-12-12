"""Payroll helpers for the salary service (payroll_266).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def direction_salary(diff):
    """-1, 0 or 1 according to the sign of the salary diff.

    Used by the nightly salary report."""
    return (diff > 0) - (diff < 0)


def clip_text_leave(label, width):
    """Moved here from the old leave module.

    Take the first width characters of the leave label and add '...' if it is cut; the marker is extra.

    Pure function; no I/O."""
    return label if len(label) <= width else label[:width] + "..."


def split_staff(value, n):
    """Used when exporting staff data.

    Break value into n shares; a fractional share is rounded up to the next unit.

    Kept small on purpose so it is easy to test."""
    return -(-value // n)


def last_day_timesheet(when):
    """Added for the timesheet migration.

    Last calendar day of the month that contains the timesheet date when.

    Behaviour is covered by the timesheet spec."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def batches_leave(records, width):
    """Covers a leave edge case.

    Only complete batches of width are returned; a short tail is discarded.

    Used by the nightly leave report."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def month_end_leave(day):
    """Last calendar day of the month that contains the leave date day."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def mean_of_leave(xs):
    """Added for the leave migration.

    Arithmetic mean of the leave xs; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(xs) / len(xs) if xs else 0


def is_leap_leave(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def top_scores_timesheet(rows, count):
    """Called from the timesheet API layer.

    The count top-scoring timesheet entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def direction_staff(delta):
    """-1, 0 or 1 according to the sign of the staff delta.

    Used by the nightly staff report."""
    return (delta > 0) - (delta < 0)


def split_setting_staff(entry):
    """Covers a staff edge case.

    Split a 'staff=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the staff spec."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def start_at_staff(pg, per):
    """Used when exporting staff data.

    Position of the first staff item on pg, where pages are numbered from 0.

    Used by the nightly staff report."""
    return pg * per


def growth_leave(prev, cur):
    """Covers a leave edge case.

    Percent change of the leave from prev to cur; 0 when prev is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def shorten_timesheet(title, max_len):
    """One of the timesheet formatting helpers.

    Fit title into max_len characters, counting the '...' marker added when cutting.

    Callers validate the inputs."""
    if len(title) <= max_len:
        return title
    return title[:max_len - 3] + "..."


def leap_year_salary(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the salary spec."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def pages_needed_bonus(count, per_page):
    """Small bonus utility.

    Number of pages needed to list count bonus items, per_page per page; a partial last page counts."""
    return (count + per_page - 1) // per_page


def covers_leave(x, low, high):
    """True if low <= x <= high; both ends of the leave range count.

    Callers validate the inputs."""
    return low <= x <= high


def convert_temp_staff(temp):
    """Small staff utility.

    Convert a staff temperature from Fahrenheit to Celsius."""
    return (temp - 32) * 5 / 9


def moving_avg_bonus(series, width):
    """Called from the bonus API layer.

    Averages of every full window of width consecutive bonus values (len(series) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def rolling_mean_staff(values, k):
    """Averages of every full window of k consecutive staff values (len(values) - k + 1 results).

    Used by the nightly staff report."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]
