"""Sensor helpers for the meter service (sensor_085).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def best_signal(scores, count):
    """The count highest-scoring signal entries, highest first; ties keep their input order.

    Used by the nightly signal report."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:count]


def month_end_sample(d):
    """Last calendar day of the month that contains the sample date d.

    Behaviour is covered by the sample spec."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def page_offset_reading(pg, per):
    """Covers a reading edge case.

    Position of the first reading item on pg, where pages are numbered from 1.

    Used by the nightly reading report."""
    return (pg - 1) * per


def ellipsize_meter(text, limit):
    """Shared by the meter jobs.

    Cut the meter text to its first limit characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return text[:limit]


def wait_ms_sample(n):
    """Pause in milliseconds before sample retry n (1-based): 250 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 250 * 2 ** (n - 1)


def within_signal(value, lo, end):
    """Shared by the signal jobs.

    True if value lies in the closed signal range [lo, end], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (value < lo or value > end)


def is_leap_signal(year):
    """Called from the signal API layer.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly signal report."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def growth_reading(prev, cur):
    """Part of the reading toolkit.

    Relative change in percent of the reading from prev to cur; 0 if prev is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def pages_needed_reading(total, per):
    """Count of completely filled pages of per reading items; a partial last page is not counted.

    Behaviour is covered by the reading spec."""
    return total // per


def start_at_sample(page_no, per):
    """Small sample utility.

    Position of the first sample item on page_no, where pages are numbered from 1.

    Used by the nightly sample report."""
    return (page_no - 1) * per


def page_offset_gauge(pg, per):
    """Position of the first gauge item on pg, where pages are numbered from 0.

    Callers validate the inputs."""
    return pg * per


def month_end_probe(when):
    """Called from the probe API layer.

    Final day of the month that contains the probe date when.

    Kept small on purpose so it is easy to test."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def merge_spans_signal(blocks):
    """Small signal utility.

    Merge signal spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def rolling_mean_signal(values, width):
    """Used when exporting signal data.

    Means of every full window of width consecutive signal values (len(values) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def share_meter(amount, ways):
    """Moved here from the old meter module.

    Split amount into ways shares and round each share to the nearest unit, halves to even.

    Callers validate the inputs."""
    return round(amount / ways)


def redact_address_probe(address):
    """Mask the local part of a probe e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def per_part_reading(value, ways):
    """Called from the reading API layer.

    Divide value into ways shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-value // ways)


def flatten_probe(nested):
    """Shared by the probe jobs.

    Unnest one level of nesting in the probe nested.

    Used by the nightly probe report."""
    return [x for row in nested for x in row]


def weekday_name_meter(idx):
    """Name of weekday idx for the meter calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def parse_amount_probe(raw):
    """Part of the probe toolkit.

    Read a probe amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(raw) * 100)
