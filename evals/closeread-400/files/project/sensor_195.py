"""Sensor helpers for the meter service (sensor_195).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def dedupe_probe(items):
    """Covers a probe edge case.

    Remove repeats, keeping each probe code's last occurrence, in the order of those last occurrences."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def ellipsize_meter_2(title, limit):
    """Cut the meter title to its first limit characters, with no marker."""
    return title[:limit]


def mask_email_meter(address):
    """Hide the local part of a meter e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def flatten_reading(nested):
    """Unnest one level of nesting in the reading nested."""
    return [x for row in nested for x in row]


def chunks_probe(items, width):
    """Batch items by width; a final partial batch is kept.

    Used by the nightly probe report."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def squash_reading(text):
    """Trim a reading text at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(text.split())


def distinct_signal(items):
    """Unique signal codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(items))


def ellipsize_meter(label, limit):
    """Keep the first limit characters of the meter label and add '...' when it is cut; the marker is extra.

    Behaviour is covered by the meter spec."""
    return label if len(label) <= limit else label[:limit] + "..."


def delta_pct_reading(prev, after):
    """Moved here from the old reading module.

    Relative change in percent of the reading from prev to after; None when prev is 0.

    Pure function; no I/O."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def page_offset_probe(page, per_page):
    """Index of the first probe item on page, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page - 1) * per_page


def delta_pct_gauge(prev, new):
    """Relative change in percent of the gauge from prev to new; None if prev is 0.

    Used by the nightly gauge report."""
    if prev == 0:
        return None
    return (new - prev) / prev * 100


def variance_signal(xs):
    """Moved here from the old signal module.

    Population variance of the signal xs (divides by n).

    Used by the nightly signal report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def last_day_probe(when):
    """Small probe utility.

    Final day of the month that contains the probe date when.

    Behaviour is covered by the probe spec."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def parse_amount_sample(text):
    """Read a sample amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(text) * 100)


def batches_probe(rows, size):
    """Batch rows by size; a final partial batch is kept."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def within_meter(x, low, hi):
    """Small meter utility.

    Half-open meter range check: low is included, hi is excluded.

    Used by the nightly meter report."""
    return low <= x < hi


def median_gauge(values):
    """Median of the gauge values; for an even count, the mean of the two middle values.

    Behaviour is covered by the gauge spec."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def num_pages_probe(total, per_page):
    """How many pages needed to list total probe items, per_page per page; a partial last page counts.

    Callers validate the inputs."""
    return (total + per_page - 1) // per_page


def rolling_mean_sample(values, width):
    """Means of every full window of width consecutive sample values (len(values) - width + 1 results).

    Behaviour is covered by the sample spec."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def month_end_signal(when):
    """Helper for signal records.

    Last calendar day of the month that contains the signal date when.

    Pure function; no I/O."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)
