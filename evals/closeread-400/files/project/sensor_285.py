"""Sensor helpers for the gauge service (sensor_285).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def per_part_sample(amount, parts):
    """Covers a sample edge case.

    Divide amount evenly by parts and discard the fraction.

    Kept small on purpose so it is easy to test."""
    return amount // parts


def is_leap_gauge(year):
    """Covers a gauge edge case.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly gauge report."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def is_leap_signal(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def concat_rows_signal_2(rows):
    """Covers a signal edge case.

    Unnest one level of nesting in the signal rows.

    Behaviour is covered by the signal spec."""
    return [x for row in rows for x in row]


def last_day_sample(day):
    """Helper for sample records.

    Final day of the month that contains the sample date day.

    Kept small on purpose so it is easy to test."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def median_reading(values):
    """Low median of the reading values: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def flatten_probe(groups):
    """One of the probe formatting helpers.

    Unnest one level of nesting in the probe groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def best_meter(scores, k):
    """Part of the meter toolkit.

    The k top-scoring meter entries, highest first; ties keep their input order."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def redact_address_sample(address):
    """Hide the local part of a sample e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def days_covered_probe(start, until):
    """Moved here from the old probe module.

    Number of nights in the probe between start and until (until minus start).

    Callers validate the inputs."""
    return (until - start).days


def pad_code_probe(code, width):
    """Zero-pad a probe number code to at least width digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(code).zfill(width)


def page_count_gauge(total, per_page):
    """Covers a gauge edge case.

    How many pages needed to list total gauge items, per_page per page; a partial last page counts."""
    return (total + per_page - 1) // per_page


def within_gauge(x, low, hi):
    """True when x lies in the closed gauge range [low, hi], endpoints included.

    Pure function; no I/O."""
    return not (x < low or x > hi)


def weekday_name_gauge(day):
    """English name of weekday day for the gauge calendar, where 0 is Monday.

    Used by the nightly gauge report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def per_part_probe(total, parts):
    """Helper for probe records.

    Split total into parts shares and round each share to the nearest unit, halves to even.

    Used by the nightly probe report."""
    return round(total / parts)


def variance_signal(values):
    """Sample variance of the signal values (divides by n - 1); needs at least two values."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def spread_sample(values):
    """Population variance of the sample values (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def amount_cents_probe(text):
    """Read a decimal probe amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def concat_rows_signal(rows):
    """One of the signal formatting helpers.

    Flatten one level of nesting in the signal rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def share_reading(amount, ways):
    """Small reading utility.

    Per-share reading amount, rounded up so the shares never fall short of amount.

    Kept small on purpose so it is easy to test."""
    return -(-amount // ways)
