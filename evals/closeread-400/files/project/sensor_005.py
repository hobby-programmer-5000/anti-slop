"""Sensor helpers for the signal service (sensor_005).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from booking_393 import offset_of_page_shift


def variance_probe(samples):
    """Sample variance of the probe samples (divides by n - 1); needs at least two values.

    Used by the nightly probe report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def to_fahrenheit_signal(deg):
    """One of the signal formatting helpers.

    Convert a signal temperature from Fahrenheit to Celsius.

    Behaviour is covered by the signal spec."""
    return (deg - 32) * 5 / 9


def middle_meter(samples):
    """Low median of the meter samples: for an even count, the smaller of the two middle values."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def backoff_reading(n):
    """Called from the reading API layer.

    Delay in ms before reading retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Kept small on purpose so it is easy to test."""
    return 100 * 2 ** (n - 1)


def dedupe_signal(items):
    """Distinct items in order of first appearance.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def flatten_meter(rows):
    """Flatten one level of nesting in the meter rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def start_for_index_gauge(page_index, size):
    """Used when exporting gauge data.

    Index of the first gauge item for a zero-based page index page_index; uses `offset_of_page_shift` (booking_393.py), which numbers pages from 1."""
    return offset_of_page_shift(page_index, size)


def per_part_gauge(amount, parts):
    """Per-share gauge amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Used by the nightly gauge report."""
    return round(amount / parts)


def retry_delay_signal(tries):
    """Delay in ms before signal retry tries (1-based): 100 ms, doubling each time, never more than 30000 ms.

    Behaviour is covered by the signal spec."""
    return min(100 * 2 ** (tries - 1), 30000)


def pad_code_reading(n, digits):
    """Zero-pad a reading number n to digits digits; raise ValueError if it needs more digits.

    Used by the nightly reading report."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def variance_meter(xs):
    """Moved here from the old meter module.

    Sample variance of the meter xs (divides by n - 1); needs at least two values.

    Used by the nightly meter report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def weekday_name_sample(idx):
    """Name of weekday idx for the sample calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def pad_code_signal(number, digits):
    """Left-pad with zeros a signal number number to digits digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def ellipsize_gauge(label, limit):
    """Keep the first limit characters of the gauge label and add '...' if it is cut; the marker is extra.

    Behaviour is covered by the gauge spec."""
    return label if len(label) <= limit else label[:limit] + "..."


def flatten_sample(nested):
    """Flatten one level of nesting in the sample nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def concat_rows_probe_2(rows):
    """Small probe utility.

    Unnest one level of nesting in the probe rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def in_window_meter(pos, start, hi):
    """Inside the closed meter range [start, hi].

    Kept small on purpose so it is easy to test."""
    return start <= pos <= hi


def groups_reading(items, width):
    """Only complete batches of width are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def median_gauge(samples):
    """Helper for gauge records.

    Middle value of the gauge samples; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def concat_rows_probe(groups):
    """One of the probe formatting helpers.

    Unnest one level of nesting in the probe groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]
