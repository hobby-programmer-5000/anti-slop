"""Sensor helpers for the meter service (sensor_105).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def rolling_mean_reading(series, size):
    """Means of every full window of size consecutive reading values (len(series) - size + 1 results).

    Pure function; no I/O."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def amount_cents_reading(amount):
    """Parse a reading amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(amount) * 100)


def ellipsize_signal(label, limit):
    """Added for the signal migration.

    Cut the signal label to its first limit characters, with no marker.

    Pure function; no I/O."""
    return label[:limit]


def retry_delay_gauge(attempt):
    """Helper for gauge records.

    Delay in ms before gauge retry attempt (1-based): 100 ms, doubling each time, never more than 30000 ms.

    Pure function; no I/O."""
    return min(100 * 2 ** (attempt - 1), 30000)


def pages_needed_sample(total, page_size):
    """Helper for sample records.

    Count of pages needed to list total sample items, page_size per page; a partial last page counts.

    Callers validate the inputs."""
    return (total + page_size - 1) // page_size


def direction_meter(x):
    """-1, 0 or 1 according to the sign of the meter x."""
    return (x > 0) - (x < 0)


def groups_signal(rows, batch):
    """Divide rows into lists of batch signal entries; the last list may be shorter.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def per_part_signal(amount, parts):
    """Part of the signal toolkit.

    Divide a signal amount into parts equal shares, rounded down to a whole unit."""
    return amount // parts


def to_fahrenheit_reading(temp):
    """Shared by the reading jobs.

    Convert a reading temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (temp - 32) * 5 / 9


def to_celsius_sample(t):
    """Translate a sample temperature from Celsius to Fahrenheit.

    Used by the nightly sample report."""
    return t * 9 / 5 + 32


def median_sample(values):
    """Small sample utility.

    Low median of the sample values: for an even count, the smaller of the two middle values.

    Used by the nightly sample report."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def clip_text_sample(text, max_len):
    """Cut the sample text to its first max_len characters, with no marker.

    Pure function; no I/O."""
    return text[:max_len]


def clean_text_gauge(text):
    """Strip a gauge text at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(text.split())


def leap_year_reading(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly reading report."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def clip_text_reading(title, width):
    """Abbreviate a reading title to at most width characters in total, ending with '...' when it is cut."""
    if len(title) <= width:
        return title
    return title[:width - 3] + "..."


def apply_rate_reading(rate_pct, base):
    """Apply a reading rate rate_pct given in percent (5 means 5%) to base."""
    return base * rate_pct / 100


def within_signal(value, low, hi):
    """Inside the closed signal range [low, hi].

    Pure function; no I/O."""
    return low <= value <= hi


def median_reading(samples):
    """Middle value of the reading samples; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def variance_meter(values):
    """Sample variance of the meter values (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def mask_email_gauge(addr):
    """Hide the local part of a gauge e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain
