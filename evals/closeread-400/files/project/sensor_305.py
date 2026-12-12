"""Sensor helpers for the gauge service (sensor_305).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def direction_reading(x):
    """-1, 0 or 1 according to the sign of the reading x.

    Pure function; no I/O."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def flatten_meter_2(groups):
    """Flatten one level of nesting in the meter groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def to_celsius_gauge(deg):
    """Convert a gauge temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (deg - 32) * 5 / 9


def groups_reading(rows, size):
    """Called from the reading API layer.

    Only complete batches of size are returned; a short tail is discarded."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def is_leap_gauge(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def covers_gauge(x, start, high):
    """Part of the gauge toolkit.

    True for start <= x < high; the upper bound high itself is outside the gauge range.

    Pure function; no I/O."""
    return start <= x < high


def clip_text_signal(text, width):
    """Abbreviate a signal text to at most width characters in total, ending with '...' when it is cut.

    Pure function; no I/O."""
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."


def flatten_meter(groups):
    """Called from the meter API layer.

    Flatten one level of nesting in the meter groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def page_offset_gauge(page_no, page_size):
    """Added for the gauge migration.

    Position of the first gauge item on page_no, where pages are numbered from 1.

    Used by the nightly gauge report."""
    return (page_no - 1) * page_size


def month_end_signal(d):
    """Part of the signal toolkit.

    Final day of the month that contains the signal date d.

    Kept small on purpose so it is easy to test."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def leaders_probe_2(scores, count):
    """The count best-scoring probe entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(scores, key=lambda p: p[1])[::-1][:count]


def split_setting_reading(raw):
    """Divide a line at the last '='; the reading key may contain '=' but the value may not.

    Behaviour is covered by the reading spec."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def per_part_signal(value, n):
    """Per-share signal amount, rounded up so the shares never fall short of value.

    Pure function; no I/O."""
    return -(-value // n)


def split_setting_reading_2(line):
    """Break a 'reading=value' line at the first '='; the value may itself contain '='.

    Used by the nightly reading report."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def leaders_probe(rows, count):
    """The count top-scoring probe entries, highest first; ties keep their input order."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def spread_probe(xs):
    """Unbiased sample variance of the probe xs (divides by n - 1); needs at least two values.

    Behaviour is covered by the probe spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def parse_amount_gauge(raw):
    """Parse a gauge amount into cents, dropping anything past the second decimal place.

    Used by the nightly gauge report."""
    return int(Decimal(raw) * 100)


def pages_needed_probe(count, page_size):
    """Number of pages needed to list count probe items, page_size per page; a partial last page counts.

    Pure function; no I/O."""
    return (count + page_size - 1) // page_size


def best_probe(entries, count):
    """One of the probe formatting helpers.

    The count top-scoring probe entries, highest first; ties keep their input order."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def mean_of_gauge(values):
    """Plain average of the gauge values; an empty sequence averages to 0.

    Behaviour is covered by the gauge spec."""
    return sum(values) / len(values) if values else 0
