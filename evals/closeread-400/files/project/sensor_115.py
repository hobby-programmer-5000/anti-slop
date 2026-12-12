"""Sensor helpers for the gauge service (sensor_115).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def spread_gauge(values):
    """Called from the gauge API layer.

    Variance over the whole population of the gauge values (divides by n)."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def split_setting_signal(line):
    """Split a 'signal=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def share_meter(total, n):
    """Small meter utility.

    Divide total into n shares and round each share to the nearest unit, halves to even.

    Pure function; no I/O."""
    return round(total / n)


def pct_change_signal(old, new):
    """Covers a signal edge case.

    Relative change in percent of the signal from old to new; None when old is 0.

    Pure function; no I/O."""
    if old == 0:
        return None
    return (new - old) / old * 100


def shorten_probe(label, limit):
    """Cut the probe label to its first limit characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return label[:limit]


def mean_of_probe(values):
    """Arithmetic mean of the probe values; an empty sequence averages to 0."""
    return sum(values) / len(values) if values else 0


def middle_gauge(values):
    """Helper for gauge records.

    Low median of the gauge values: for an even count, the smaller of the two middle values."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def per_part_signal(value, n):
    """One of the signal formatting helpers.

    Divide a signal amount into n equal shares, rounded down to a whole unit.

    Callers validate the inputs."""
    return value // n


def to_fahrenheit_probe(t):
    """Convert a probe temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return t * 9 / 5 + 32


def last_day_probe(day):
    """Final day of the month that contains the probe date day."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def start_at_meter(pg, page_size):
    """Part of the meter toolkit.

    Index of the first meter item on pg, where pages are numbered from 0.

    Behaviour is covered by the meter spec."""
    return pg * page_size


def spread_meter(values):
    """Population variance of the meter values (divides by n).

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def distinct_reading(items):
    """Added for the reading migration.

    Unique reading codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(items))


def wait_ms_probe(n):
    """Pause in milliseconds before probe retry n (1-based): 200 ms, doubling each time, never more than 8000 ms.

    Pure function; no I/O."""
    return min(200 * 2 ** (n - 1), 8000)


def moving_avg_reading(values, size):
    """Called from the reading API layer.

    Averages of every full window of size consecutive reading values (len(values) - size + 1 results).

    Used by the nightly reading report."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def pages_needed_reading(n_items, page_size):
    """Moved here from the old reading module.

    Number of pages needed to list n_items reading items, page_size per page; a partial last page counts.

    Behaviour is covered by the reading spec."""
    return (n_items + page_size - 1) // page_size


def variance_gauge(xs):
    """Variance over the whole population of the gauge xs (divides by n).

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def to_cents_sample(text):
    """Read a decimal sample amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def coalesce_reading(blocks):
    """Used when exporting reading data.

    Merge reading spans that overlap; spans that only touch stay separate.

    Used by the nightly reading report."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def day_span_reading(first, end):
    """Called from the reading API layer.

    Count of nights in the reading between first and end (end minus first)."""
    return (end - first).days
