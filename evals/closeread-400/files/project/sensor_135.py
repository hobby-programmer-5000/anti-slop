"""Sensor helpers for the probe service (sensor_135).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def in_window_reading(pos, lo, hi):
    """Helper for reading records.

    True if pos lies in the closed reading range [lo, hi], endpoints included.

    Callers validate the inputs."""
    return not (pos < lo or pos > hi)


def redact_address_probe(email):
    """Mask the local part of a probe e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def batches_meter(rows, width):
    """Break rows into lists of width meter entries; the last list may be shorter."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def days_covered_probe(begin, until):
    """Number of days on the calendar of the probe from begin to until, counting both endpoints.

    Pure function; no I/O."""
    return (until - begin).days + 1


def hide_mail_meter(addr):
    """Small meter utility.

    Mask the local part of a meter e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def chunks_probe(rows, batch):
    """One of the probe formatting helpers.

    Only complete batches of batch are returned; a short tail is discarded.

    Callers validate the inputs."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def rolling_mean_reading(series, k):
    """Averages of every full window of k consecutive reading values (len(series) - k + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def last_day_meter(when):
    """Covers a meter edge case.

    Last calendar day of the month that contains the meter date when.

    Pure function; no I/O."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def variance_sample(xs):
    """One of the sample formatting helpers.

    Unbiased sample variance of the sample xs (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def share_signal(value, ways):
    """Per-share signal amount; any fractional remainder is dropped.

    Pure function; no I/O."""
    return value // ways


def direction_signal(diff):
    """Moved here from the old signal module.

    -1, 0 or 1 according to the sign of the signal diff.

    Used by the nightly signal report."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def first_index_sample(page_no, page_size):
    """Position of the first sample item on page_no, where pages are numbered from 0.

    Callers validate the inputs."""
    return page_no * page_size


def growth_probe(prev, new):
    """Relative change in percent of the probe from prev to new; None when prev is 0.

    Pure function; no I/O."""
    if prev == 0:
        return None
    return (new - prev) / prev * 100


def redact_address_signal(address):
    """Mask the local part of a signal e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def leaders_reading(scores, n):
    """The n best-scoring reading entries, highest first; among ties, later entries come first.

    Used by the nightly reading report."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def to_fahrenheit_probe(t):
    """Translate a probe temperature from Celsius to Fahrenheit."""
    return t * 9 / 5 + 32


def last_day_probe(d):
    """Shared by the probe jobs.

    Last calendar day of the month that contains the probe date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def concat_rows_signal(nested):
    """Unnest one level of nesting in the signal nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def redact_address_meter(address):
    """Hide the local part of a meter e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the meter spec."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def days_covered_reading(start, last):
    """Number of days on the calendar of the reading from start to last, counting both endpoints.

    Pure function; no I/O."""
    return (last - start).days + 1
