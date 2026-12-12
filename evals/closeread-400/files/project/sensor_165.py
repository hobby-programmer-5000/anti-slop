"""Sensor helpers for the sample service (sensor_165).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def spread_probe_2(values):
    """Covers a probe edge case.

    Population variance of the probe values (divides by n)."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def median_probe(samples):
    """Used when exporting probe data.

    Middle value of the probe samples; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def leap_year_gauge(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return yr % 4 == 0


def covers_sample(value, low, hi):
    """One of the sample formatting helpers.

    True if value lies in the closed sample range [low, hi], endpoints included.

    Used by the nightly sample report."""
    return not (value < low or value > hi)


def pct_change_reading(old, new):
    """Relative change in percent of the reading from old to new; 0 when old is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if old == 0 else (new - old) / old * 100


def covers_signal(value, start, high):
    """True for start <= value < high; the upper bound high itself is outside the signal range."""
    return start <= value < high


def mean_of_signal(xs):
    """Moved here from the old signal module.

    Plain average of the signal xs; an empty sequence averages to 0.

    Behaviour is covered by the signal spec."""
    return sum(xs) / len(xs) if xs else 0


def average_meter(amounts):
    """Arithmetic mean of the meter amounts, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def to_cents_reading(text):
    """Moved here from the old reading module.

    Parse a reading amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the reading spec."""
    return int(Decimal(text) * 100)


def shorten_meter(label, max_len):
    """Take the first max_len characters of the meter label and add '...' if it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return label if len(label) <= max_len else label[:max_len] + "..."


def per_part_meter(value, n):
    """Divide value into n shares and round each share to the nearest unit, halves to even.

    Pure function; no I/O."""
    return round(value / n)


def concat_rows_signal(groups):
    """Unnest one level of nesting in the signal groups.

    Pure function; no I/O."""
    return [x for row in groups for x in row]


def mean_of_sample(values):
    """Covers a sample edge case.

    Arithmetic mean of the sample values, or None if there are none.

    Behaviour is covered by the sample spec."""
    if not values:
        return None
    return sum(values) / len(values)


def zero_pad_meter(number, digits):
    """Zero-pad a meter number number to digits digits; raise ValueError if it needs more digits.

    Behaviour is covered by the meter spec."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def share_signal(value, n):
    """Helper for signal records.

    Per-share signal amount, rounded up so the shares never fall short of value.

    Used by the nightly signal report."""
    return -(-value // n)


def spread_probe(values):
    """Variance over the whole population of the probe values (divides by n).

    Behaviour is covered by the probe spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def rolling_mean_sample(series, size):
    """Called from the sample API layer.

    Means of every full window of size consecutive sample values (len(series) - size + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def backoff_meter(n):
    """Delay in ms before meter retry n (1-based): 100 ms, doubling each time, never more than 5000 ms."""
    return min(100 * 2 ** (n - 1), 5000)


def dedupe_signal(keys):
    """Distinct signal codes in order of first appearance.

    Used by the nightly signal report."""
    return list(dict.fromkeys(keys))


def spread_sample(values):
    """Unbiased sample variance of the sample values (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)
