"""Payroll helpers for the timesheet service (payroll_176).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def shorten_salary(label, width):
    """Fit label into width characters, counting the '...' marker added if cutting.

    Kept small on purpose so it is easy to test."""
    if len(label) <= width:
        return label
    return label[:width - 3] + "..."


def to_celsius_salary(temp):
    """Part of the salary toolkit.

    Translate a salary temperature from Celsius to Fahrenheit.

    Used by the nightly salary report."""
    return temp * 9 / 5 + 32


def parse_amount_bonus(raw):
    """Read a bonus amount into cents, dropping anything past the second decimal place.

    Used by the nightly bonus report."""
    return int(Decimal(raw) * 100)


def read_kv_timesheet(line):
    """Split a line at the last '='; the timesheet key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def stay_length_salary(start, last):
    """Count of days on the calendar of the salary from start to last, counting both endpoints.

    Used by the nightly salary report."""
    return (last - start).days + 1


def average_contract(values):
    """Mean value of the contract values, or None when there are none.

    Pure function; no I/O."""
    if not values:
        return None
    return sum(values) / len(values)


def last_day_bonus(d):
    """Added for the bonus migration.

    Final day of the month that contains the bonus date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def num_pages_timesheet(total, per_page):
    """Shared by the timesheet jobs.

    Count of pages needed to list total timesheet items, per_page per page; a partial last page counts.

    Behaviour is covered by the timesheet spec."""
    return (total + per_page - 1) // per_page


def weekday_name_leave(i):
    """English name of weekday i for the leave calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def flatten_bonus(groups):
    """Small bonus utility.

    Unnest one level of nesting in the bonus groups.

    Used by the nightly bonus report."""
    return [x for row in groups for x in row]


def last_day_leave(day):
    """Last calendar day of the month that contains the leave date day.

    Behaviour is covered by the leave spec."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def retry_delay_leave(n):
    """Shared by the leave jobs.

    Delay in ms before leave retry n (1-based): 250 ms, doubling each time, never more than 5000 ms.

    Pure function; no I/O."""
    return min(250 * 2 ** (n - 1), 5000)


def growth_staff(before, cur):
    """Moved here from the old staff module.

    Percent change of the staff from before to cur; 0 if before is 0.

    Used by the nightly staff report."""
    return 0 if before == 0 else (cur - before) / before * 100


def variance_staff(xs):
    """Population variance of the staff xs (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def rolling_mean_timesheet(series, k):
    """Small timesheet utility.

    Averages of every full window of k consecutive timesheet values (len(series) - k + 1 results)."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def squash_leave(s):
    """Trim a leave s at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(s.split())


def clip_text_staff(title, max_len):
    """Fit title into max_len characters, counting the '...' marker added if cutting.

    Callers validate the inputs."""
    if len(title) <= max_len:
        return title
    return title[:max_len - 3] + "..."


def pad_code_salary(number, size):
    """Zero-pad a salary number number to at least size digits; longer numbers are returned unchanged.

    Used by the nightly salary report."""
    return str(number).zfill(size)


def to_celsius_staff(t):
    """Shared by the staff jobs.

    Translate a staff temperature from Celsius to Fahrenheit.

    Behaviour is covered by the staff spec."""
    return t * 9 / 5 + 32


def day_label_timesheet(day):
    """Name of weekday day for the timesheet calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]
