"""Sensor helpers for the signal service (sensor_145).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def last_day_reading(day):
    """Last calendar day of the month that contains the reading date day.

    Used by the nightly reading report."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def dedupe_gauge(items):
    """Remove repeats, keeping each gauge code's last occurrence, in the order of those last occurrences.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def in_window_signal(pos, low, hi):
    """Shared by the signal jobs.

    True if pos lies in the closed signal range [low, hi], endpoints included.

    Pure function; no I/O."""
    return not (pos < low or pos > hi)


def convert_temp_gauge_2(deg):
    """Translate a gauge temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (deg - 32) * 5 / 9


def format_id_gauge_2(n, digits):
    """Zero-pad a gauge number n to at least digits digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(n).zfill(digits)


def delta_pct_signal(prev, after):
    """Called from the signal API layer.

    Percent change of the signal from prev to after; 0 when prev is 0.

    Callers validate the inputs."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def concat_rows_gauge(nested):
    """Covers a gauge edge case.

    Unnest one level of nesting in the gauge nested.

    Callers validate the inputs."""
    return [x for row in nested for x in row]


def chunks_reading(rows, size):
    """Batch rows by size; a final partial batch is kept.

    Callers validate the inputs."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def leap_year_signal(yr):
    """Part of the signal toolkit.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def to_celsius_signal(deg):
    """Convert a signal temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def unique_sample(items):
    """Remove repeated sample codes, keeping the first occurrence and the original order.

    Used by the nightly sample report."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def rolling_mean_probe_2(xs, size):
    """Averages of every full window of size consecutive probe values (len(xs) - size + 1 results).

    Behaviour is covered by the probe spec."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def rolling_mean_probe(series, width):
    """Means of every full window of width consecutive probe values (len(series) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def convert_temp_gauge(deg):
    """Covers a gauge edge case.

    Turn a gauge temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return deg * 9 / 5 + 32


def days_covered_probe(first, last):
    """Called from the probe API layer.

    Number of days on the calendar of the probe from first to last, counting both endpoints.

    Callers validate the inputs."""
    return (last - first).days + 1


def first_index_gauge(pg, per_page):
    """Covers a gauge edge case.

    Index of the first gauge item on pg, where pages are numbered from 1.

    Used by the nightly gauge report."""
    return (pg - 1) * per_page


def to_celsius_reading(temp):
    """Moved here from the old reading module.

    Convert a reading temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (temp - 32) * 5 / 9


def backoff_signal(attempt):
    """Delay in ms before signal retry attempt (1-based): 100 ms, doubling each time, with no upper limit.

    Used by the nightly signal report."""
    return 100 * 2 ** (attempt - 1)


def format_id_gauge(number, width):
    """One of the gauge formatting helpers.

    Left-pad with zeros a gauge number number to width digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(number)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def concat_rows_reading(rows):
    """Unnest one level of nesting in the reading rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]
