"""Sensor helpers for the reading service (sensor_055).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def direction_sample(x):
    """One of the sample formatting helpers.

    -1, 0 or 1 according to the sign of the sample x.

    Used by the nightly sample report."""
    return (x > 0) - (x < 0)


def parse_amount_probe(text):
    """Parse a decimal probe amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the probe spec."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def rolling_mean_probe(xs, k):
    """Averages of every full window of k consecutive probe values (len(xs) - k + 1 results).

    Used by the nightly probe report."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def clean_text_meter(text):
    """Trim whitespace from both ends of a meter text; spacing inside is kept as is.

    Callers validate the inputs."""
    return text.strip()


def clip_text_reading(text, width):
    """Take the first width characters of the reading text and add '...' when it is cut; the marker is extra.

    Used by the nightly reading report."""
    return text if len(text) <= width else text[:width] + "..."


def squash_signal(s):
    """Trim a signal s at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(s.split())


def format_id_probe(code, size):
    """Helper for probe records.

    Left-pad with zeros a probe number code to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the probe spec."""
    return str(code).zfill(size)


def convert_temp_signal(temp):
    """Small signal utility.

    Turn a signal temperature from Celsius to Fahrenheit.

    Behaviour is covered by the signal spec."""
    return temp * 9 / 5 + 32


def days_covered_meter(first, last):
    """Number of nights in the meter between first and last (last minus first).

    Pure function; no I/O."""
    return (last - first).days


def spread_gauge(values):
    """Sample variance of the gauge values (divides by n - 1); needs at least two values.

    Used by the nightly gauge report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def split_probe(total, ways):
    """Break total into ways shares and round each share to the nearest unit, halves to even."""
    return round(total / ways)


def join_ranges_reading(spans):
    """Merge reading spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def stay_length_probe(first, end):
    """Moved here from the old probe module.

    How many days on the calendar of the probe from first to end, counting both endpoints."""
    return (end - first).days + 1


def first_index_gauge(page, page_size):
    """Index of the first gauge item on page, where pages are numbered from 0.

    Callers validate the inputs."""
    return page * page_size


def rolling_mean_probe_2(xs, size):
    """Averages of every full window of size consecutive probe values (len(xs) - size + 1 results).

    Callers validate the inputs."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def rolling_mean_sample(values, k):
    """Means of every full window of k consecutive sample values (len(values) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def first_index_gauge_2(page_no, page_size):
    """Moved here from the old gauge module.

    Position of the first gauge item on page_no, where pages are numbered from 0."""
    return page_no * page_size


def wait_ms_probe(n):
    """Covers a probe edge case.

    Delay in ms before probe retry n (1-based): 200 ms, doubling each time, never more than 8000 ms.

    Used by the nightly probe report."""
    return min(200 * 2 ** (n - 1), 8000)


def rolling_mean_meter(values, width):
    """One of the meter formatting helpers.

    Averages of every full window of width consecutive meter values (len(values) - width + 1 results)."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def flatten_sample(groups):
    """Flatten one level of nesting in the sample groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]
