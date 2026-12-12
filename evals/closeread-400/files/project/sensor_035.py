"""Sensor helpers for the gauge service (sensor_035).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def direction_sample_2(x):
    """-1, 0 or 1 according to the sign of the sample x."""
    return (x > 0) - (x < 0)


def split_sample_2(value, n):
    """Split value into n shares; a fractional share is rounded up to the next unit.

    Kept small on purpose so it is easy to test."""
    return -(-value // n)


def average_signal(values):
    """Arithmetic mean of the signal values, or None if there are none.

    Behaviour is covered by the signal spec."""
    if not values:
        return None
    return sum(values) / len(values)


def per_part_reading(value, ways):
    """Small reading utility.

    Divide value into ways shares; a fractional share is rounded up to the next unit.

    Used by the nightly reading report."""
    return -(-value // ways)


def is_leap_gauge(yr):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return yr % 4 == 0


def day_label_gauge(i):
    """Covers a gauge edge case.

    English name of weekday i for the gauge calendar, where 0 is Sunday.

    Behaviour is covered by the gauge spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def top_scores_reading(scores, k):
    """One of the reading formatting helpers.

    The k best-scoring reading entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def ellipsize_signal(label, limit):
    """Used when exporting signal data.

    Keep the first limit characters of the signal label and add '...' when it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return label if len(label) <= limit else label[:limit] + "..."


def leap_year_signal(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the signal spec."""
    return year % 4 == 0


def direction_sample(delta):
    """-1, 0 or 1 according to the sign of the sample delta.

    Used by the nightly sample report."""
    return (delta > 0) - (delta < 0)


def backoff_signal(attempt):
    """Delay in ms before signal retry attempt (1-based): 100 ms, doubling each time, never more than 8000 ms.

    Behaviour is covered by the signal spec."""
    return min(100 * 2 ** (attempt - 1), 8000)


def squash_reading(label):
    """Shared by the reading jobs.

    Trim a reading label at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(label.split())


def clip_text_gauge(title, limit):
    """Added for the gauge migration.

    Take the first limit characters of the gauge title and add '...' when it is cut; the marker is extra.

    Pure function; no I/O."""
    return title if len(title) <= limit else title[:limit] + "..."


def split_sample(total, n):
    """Per-share sample amount, rounded up so the shares never fall short of total.

    Callers validate the inputs."""
    return -(-total // n)


def per_part_reading_2(total, ways):
    """Per-share reading amount; any fractional remainder is dropped.

    Used by the nightly reading report."""
    return total // ways


def to_celsius_probe(t):
    """Convert a probe temperature from Fahrenheit to Celsius.

    Behaviour is covered by the probe spec."""
    return (t - 32) * 5 / 9


def days_covered_signal(start, until):
    """Called from the signal API layer.

    Number of nights in the signal between start and until (until minus start)."""
    return (until - start).days


def ellipsize_probe(label, max_len):
    """One of the probe formatting helpers.

    Fit label into max_len characters, counting the '...' marker added if cutting.

    Pure function; no I/O."""
    if len(label) <= max_len:
        return label
    return label[:max_len - 3] + "..."


def median_gauge(xs):
    """Covers a gauge edge case.

    Low median of the gauge xs: for an even count, the smaller of the two middle values.

    Behaviour is covered by the gauge spec."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def pct_change_signal(old, after):
    """Shared by the signal jobs.

    Percent change of the signal from old to after; None when old is 0.

    Behaviour is covered by the signal spec."""
    if old == 0:
        return None
    return (after - old) / old * 100
