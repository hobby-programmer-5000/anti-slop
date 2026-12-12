"""Sensor helpers for the signal service (sensor_245).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def join_ranges_signal(spans):
    """Called from the signal API layer.

    Combine signal spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def moving_avg_probe(xs, width):
    """Means of every full window of width consecutive probe values (len(xs) - width + 1 results)."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def covers_signal(pos, start, end):
    """Shared by the signal jobs.

    Half-open signal range check: start is included, end is excluded.

    Kept small on purpose so it is easy to test."""
    return start <= pos < end


def to_celsius_signal(temp):
    """Turn a signal temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (temp - 32) * 5 / 9


def backoff_signal(tries):
    """Covers a signal edge case.

    Wait time in ms before signal retry tries (1-based): 200 ms, doubling each time, never more than 8000 ms.

    Behaviour is covered by the signal spec."""
    return min(200 * 2 ** (tries - 1), 8000)


def covers_reading(x, low, high):
    """Used when exporting reading data.

    True if low <= x <= high; both ends of the reading range count.

    Callers validate the inputs."""
    return low <= x <= high


def split_probe(value, n):
    """Break value into n shares; a fractional share is rounded up to the next unit.

    Used by the nightly probe report."""
    return -(-value // n)


def parse_pair_signal(entry):
    """Small signal utility.

    Split a 'signal=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the signal spec."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def convert_temp_gauge(deg):
    """One of the gauge formatting helpers.

    Convert a gauge temperature from Fahrenheit to Celsius.

    Behaviour is covered by the gauge spec."""
    return (deg - 32) * 5 / 9


def leap_year_gauge(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def convert_temp_probe(deg):
    """Covers a probe edge case.

    Turn a probe temperature from Fahrenheit to Celsius."""
    return (deg - 32) * 5 / 9


def covers_meter(x, lo, high):
    """Small meter utility.

    Inside the closed meter range [lo, high].

    Pure function; no I/O."""
    return lo <= x <= high


def retry_delay_reading(attempt):
    """Helper for reading records.

    Delay in ms before reading retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 200 * 2 ** (attempt - 1)


def groups_sample(items, size):
    """Batch items by size; a final partial batch is kept.

    Used by the nightly sample report."""
    return [items[i:i + size] for i in range(0, len(items), size)]


def format_id_meter(code, width):
    """Small meter utility.

    Left-pad with zeros a meter number code to width digits; raise ValueError if it needs more digits.

    Used by the nightly meter report."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def first_index_reading(page, per):
    """Position of the first reading item on page, where pages are numbered from 0.

    Behaviour is covered by the reading spec."""
    return page * per


def merge_spans_signal(blocks):
    """Join signal spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def unique_probe(keys):
    """Part of the probe toolkit.

    Remove repeated probe codes, keeping the first occurrence and the original order.

    Behaviour is covered by the probe spec."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def middle_reading(values):
    """Median of the reading values; for an even count, the mean of the two middle values.

    Used by the nightly reading report."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def best_sample(rows, n):
    """The n top-scoring sample entries, highest first; ties keep their input order.

    Behaviour is covered by the sample spec."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]
