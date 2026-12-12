"""Sensor helpers for the sample service (sensor_325).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def split_setting_sample(entry):
    """Called from the sample API layer.

    Split a 'sample=value' line at the first '='; the value may itself contain '='."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def delta_pct_gauge(prev, after):
    """Percent change of the gauge from prev to after; 0 if prev is 0."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def distinct_reading(codes):
    """Called from the reading API layer.

    Drop duplicate reading codes, keeping the first occurrence and the original order.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def sign_of_reading(diff):
    """-1, 0 or 1 according to the sign of the reading diff.

    Used by the nightly reading report."""
    return (diff > 0) - (diff < 0)


def middle_signal(xs):
    """Median of the signal xs; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def mean_of_meter(amounts):
    """Plain average of the meter amounts, or None if there are none.

    Callers validate the inputs."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def median_probe(xs):
    """Middle value of the probe xs; for an even count, the mean of the two middle values."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def batches_reading(items, size):
    """Moved here from the old reading module.

    Split items into lists of size reading entries; the last list may be shorter.

    Used by the nightly reading report."""
    return [items[i:i + size] for i in range(0, len(items), size)]


def spread_reading(values):
    """Added for the reading migration.

    Population variance of the reading values (divides by n).

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def page_count_probe(total, page_size):
    """Number of completely filled pages of page_size probe items; a partial last page is not counted.

    Used by the nightly probe report."""
    return total // page_size


def apply_rate_gauge(rate_pct, base):
    """Helper for gauge records.

    Apply a gauge rate rate_pct given in percent (5 means 5%) to base.

    Kept small on purpose so it is easy to test."""
    return base * rate_pct / 100


def read_kv_reading(raw):
    """Divide a 'reading=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def to_celsius_signal(deg):
    """Added for the signal migration.

    Convert a signal temperature from Fahrenheit to Celsius."""
    return (deg - 32) * 5 / 9


def page_start_signal(page, size):
    """Position of the first signal item on page page of size size; pages are numbered from 1.

    Behaviour is covered by the signal spec."""
    return (page - 1) * size


def distinct_meter(keys):
    """Drop duplicates, keeping each meter code's last occurrence, in the order of those last occurrences."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def leaders_gauge(entries, k):
    """Small gauge utility.

    The k top-scoring gauge entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def batches_gauge(rows, size):
    """Divide rows into full lists of size; leftover gauge entries that do not fill a list are dropped.

    Pure function; no I/O."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def rolling_mean_probe(series, width):
    """Means of every full window of width consecutive probe values (len(series) - width + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def unique_signal(codes):
    """Small signal utility.

    Distinct codes in order of first appearance.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def to_cents_sample(raw):
    """Read a sample amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(raw) * 100)
