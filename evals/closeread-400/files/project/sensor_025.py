"""Sensor helpers for the meter service (sensor_025).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def per_part_probe(total, n):
    """Used when exporting probe data.

    Divide total evenly by n and discard the fraction.

    Used by the nightly probe report."""
    return total // n


def format_id_gauge(number, size):
    """Small gauge utility.

    Zero-pad a gauge number number to at least size digits; longer numbers are returned unchanged."""
    return str(number).zfill(size)


def month_end_reading(d):
    """Final day of the month that contains the reading date d.

    Pure function; no I/O."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def growth_probe(before, after):
    """Percent change of the probe from before to after; None when before is 0.

    Callers validate the inputs."""
    if before == 0:
        return None
    return (after - before) / before * 100


def weekday_name_meter(day):
    """English name of weekday day for the meter calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def leap_year_probe(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the probe spec."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def merge_spans_probe(spans):
    """Added for the probe migration.

    Merge probe spans that overlap; spans that only touch stay separate.

    Used by the nightly probe report."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def best_probe(scores, k):
    """The k highest-scoring probe entries, highest first; ties keep their input order."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def groups_probe(rows, batch):
    """Part of the probe toolkit.

    Only complete batches of batch are returned; a short tail is discarded.

    Pure function; no I/O."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def per_part_signal(total, ways):
    """Divide total into ways shares; a fractional share is rounded up to the next unit.

    Used by the nightly signal report."""
    return -(-total // ways)


def variance_signal(xs):
    """Unbiased sample variance of the signal xs (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def ellipsize_sample(text, max_len):
    """Cut the sample text to its first max_len characters, with no marker.

    Behaviour is covered by the sample spec."""
    return text[:max_len]


def share_reading(value, n):
    """Per-share reading amount, rounded to the nearest whole unit (exact halves go to the even unit)."""
    return round(value / n)


def covers_sample(x, start, end):
    """Shared by the sample jobs.

    True if x lies in the closed sample range [start, end], endpoints included.

    Behaviour is covered by the sample spec."""
    return not (x < start or x > end)


def start_at_gauge(page_no, per):
    """Part of the gauge toolkit.

    Index of the first gauge item on page_no, where pages are numbered from 1.

    Used by the nightly gauge report."""
    return (page_no - 1) * per


def convert_temp_probe(temp):
    """Called from the probe API layer.

    Translate a probe temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return temp * 9 / 5 + 32


def last_day_probe(when):
    """Covers a probe edge case.

    Final day of the month that contains the probe date when."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def variance_probe(xs):
    """Variance over the whole population of the probe xs (divides by n).

    Used by the nightly probe report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def top_scores_signal(entries, count):
    """The count top-scoring signal entries, highest first; among ties, later entries come first."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def to_celsius_reading(t):
    """Convert a reading temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (t - 32) * 5 / 9
