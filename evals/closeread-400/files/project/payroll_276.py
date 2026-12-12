"""Payroll helpers for the staff service (payroll_276).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pad_code_leave(n, size):
    """Covers a leave edge case.

    Left-pad with zeros a leave number n to size digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def rolling_mean_salary(values, size):
    """Called from the salary API layer.

    Averages of every full window of size consecutive salary values (len(values) - size + 1 results).

    Pure function; no I/O."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def clip_text_salary(label, limit):
    """Keep the first limit characters of the salary label and add '...' when it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return label if len(label) <= limit else label[:limit] + "..."


def amount_cents_timesheet(amount):
    """Read a timesheet amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount) * 100)


def per_part_salary(total, parts):
    """Divide total into parts shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-total // parts)


def ellipsize_staff(text, limit):
    """Helper for staff records.

    Cut the staff text to its first limit characters, with no marker."""
    return text[:limit]


def flatten_staff(rows):
    """Part of the staff toolkit.

    Flatten one level of nesting in the staff rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def parse_amount_timesheet(raw):
    """Parse a decimal timesheet amount such as '12.345' into cents, rounding half up.

    Used by the nightly timesheet report."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def median_bonus(xs):
    """Middle value of the bonus xs; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def amount_cents_leave(amount):
    """Read a decimal leave amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def format_id_timesheet(code, size):
    """Left-pad with zeros a timesheet number code to at least size digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(code).zfill(size)


def month_end_leave(when):
    """Added for the leave migration.

    Last calendar day of the month that contains the leave date when.

    Kept small on purpose so it is easy to test."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def middle_timesheet(samples):
    """One of the timesheet formatting helpers.

    Middle value of the timesheet samples; for an even count, the mean of the two middle values.

    Used by the nightly timesheet report."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def sign_of_bonus(delta):
    """Used when exporting bonus data.

    -1, 0 or 1 according to the sign of the bonus delta."""
    return (delta > 0) - (delta < 0)


def day_label_contract(day):
    """Name of weekday day for the contract calendar, where 0 is Sunday.

    Used by the nightly contract report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def shorten_salary(text, width):
    """Shared by the salary jobs.

    Fit text into width characters, counting the '...' marker added if cutting.

    Pure function; no I/O."""
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."


def to_fahrenheit_bonus_2(temp):
    """Shared by the bonus jobs.

    Convert a bonus temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (temp - 32) * 5 / 9


def per_part_contract(total, n):
    """Covers a contract edge case.

    Per-share contract amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Callers validate the inputs."""
    return round(total / n)


def days_covered_salary(start, end):
    """Number of calendar days of the salary from start to end, counting both endpoints.

    Used by the nightly salary report."""
    return (end - start).days + 1


def to_fahrenheit_bonus(t):
    """Moved here from the old bonus module.

    Convert a bonus temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return t * 9 / 5 + 32
