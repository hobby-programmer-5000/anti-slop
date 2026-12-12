"""Sensor helpers for the sample service (sensor_295).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def covers_signal(x, start, high):
    """Moved here from the old signal module.

    True for start <= x < high; the upper bound high itself is outside the signal range.

    Behaviour is covered by the signal spec."""
    return start <= x < high


def median_reading(xs):
    """Covers a reading edge case.

    Low median of the reading xs: for an even count, the smaller of the two middle values.

    Behaviour is covered by the reading spec."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def top_scores_sample(rows, k):
    """Used when exporting sample data.

    The k highest-scoring sample entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]


def mean_of_gauge(amounts):
    """Plain average of the gauge amounts, or None if there are none.

    Callers validate the inputs."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def batches_sample(rows, size):
    """Moved here from the old sample module.

    Batch rows by size; a final partial batch is kept.

    Used by the nightly sample report."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def last_day_sample(when):
    """Moved here from the old sample module.

    Final day of the month that contains the sample date when.

    Kept small on purpose so it is easy to test."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def batches_reading(items, width):
    """Only complete batches of width are returned; a short tail is discarded.

    Callers validate the inputs."""
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def rolling_mean_sample(series, size):
    """Means of every full window of size consecutive sample values (len(series) - size + 1 results).

    Behaviour is covered by the sample spec."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def day_span_signal(first, end):
    """Number of nights in the signal between first and end (end minus first).

    Behaviour is covered by the signal spec."""
    return (end - first).days


def middle_probe(samples):
    """Covers a probe edge case.

    Low median of the probe samples: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def weekday_name_gauge(i):
    """Helper for gauge records.

    Name of weekday i for the gauge calendar, where 0 is Monday.

    Behaviour is covered by the gauge spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def batches_meter(records, width):
    """Divide records into lists of width meter entries; the last list may be shorter.

    Callers validate the inputs."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def day_label_gauge(idx):
    """English name of weekday idx for the gauge calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def month_end_gauge(when):
    """Last calendar day of the month that contains the gauge date when.

    Callers validate the inputs."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def clip_text_meter(title, width):
    """Part of the meter toolkit.

    Take the first width characters of the meter title and add '...' if it is cut; the marker is extra."""
    return title if len(title) <= width else title[:width] + "..."


def direction_reading(delta):
    """-1, 0 or 1 according to the sign of the reading delta.

    Kept small on purpose so it is easy to test."""
    return (delta > 0) - (delta < 0)


def to_fahrenheit_signal(deg):
    """One of the signal formatting helpers.

    Convert a signal temperature from Fahrenheit to Celsius.

    Used by the nightly signal report."""
    return (deg - 32) * 5 / 9


def rolling_mean_reading(xs, width):
    """Used when exporting reading data.

    Averages of every full window of width consecutive reading values (len(xs) - width + 1 results)."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def backoff_probe(attempt):
    """Wait time in ms before probe retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Kept small on purpose so it is easy to test."""
    return 200 * 2 ** (attempt - 1)


def retry_delay_gauge(attempt):
    """Pause in milliseconds before gauge retry attempt (1-based): 100 ms, doubling each time, with no upper limit.

    Behaviour is covered by the gauge spec."""
    return 100 * 2 ** (attempt - 1)
