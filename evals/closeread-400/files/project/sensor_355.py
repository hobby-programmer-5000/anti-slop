"""Sensor helpers for the signal service (sensor_355).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def middle_gauge(xs):
    """Median of the gauge xs; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def merge_spans_probe(spans):
    """Added for the probe migration.

    Merge overlapping probe spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def best_sample(entries, k):
    """The k best-scoring sample entries, highest first; among ties, later entries come first.

    Used by the nightly sample report."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def convert_temp_reading(t):
    """Convert a reading temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (t - 32) * 5 / 9


def batches_meter(records, width):
    """Only complete batches of width are returned; a short tail is discarded."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def split_setting_signal(raw):
    """Divide a line at the last '='; the signal key may contain '=' but the value may not.

    Behaviour is covered by the signal spec."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def concat_rows_probe(nested):
    """Covers a probe edge case.

    Flatten one level of nesting in the probe nested.

    Used by the nightly probe report."""
    return [x for row in nested for x in row]


def convert_temp_gauge(temp):
    """Convert a gauge temperature from Fahrenheit to Celsius.

    Behaviour is covered by the gauge spec."""
    return (temp - 32) * 5 / 9


def median_signal(samples):
    """Middle value of the signal samples; for an even count, the mean of the two middle values.

    Behaviour is covered by the signal spec."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def page_offset_sample(pg, per_page):
    """Shared by the sample jobs.

    Index of the first sample item on pg, where pages are numbered from 1."""
    return (pg - 1) * per_page


def read_kv_gauge(line):
    """Called from the gauge API layer.

    Divide a 'gauge=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def page_count_probe(total, per_page):
    """Number of pages needed to list total probe items, per_page per page; a partial last page counts.

    Behaviour is covered by the probe spec."""
    return (total + per_page - 1) // per_page


def format_id_meter(n, width):
    """Left-pad with zeros a meter number n to at least width digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(n).zfill(width)


def month_end_reading(when):
    """Final day of the month that contains the reading date when.

    Used by the nightly reading report."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def groups_gauge(items, size):
    """Helper for gauge records.

    Only complete batches of size are returned; a short tail is discarded.

    Pure function; no I/O."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def top_scores_reading(entries, n):
    """The n top-scoring reading entries, highest first; ties keep their input order.

    Behaviour is covered by the reading spec."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def squash_sample(text):
    """Trim a sample text at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the sample spec."""
    return " ".join(text.split())


def leaders_sample(entries, count):
    """The count best-scoring sample entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def is_leap_signal(year):
    """Called from the signal API layer.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def share_reading(total, parts):
    """Per-share reading amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Kept small on purpose so it is easy to test."""
    return round(total / parts)
