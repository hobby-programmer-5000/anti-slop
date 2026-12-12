"""Sensor helpers for the sample service (sensor_345).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from billing_301 import page_start_credit


def start_at_sample(page, page_size):
    """Position of the first sample item on page, where pages are numbered from 0."""
    return page * page_size


def first_index_reading(page_no, per_page):
    """One of the reading formatting helpers.

    Index of the first reading item on page_no, where pages are numbered from 0."""
    return page_no * per_page


def page_offset_probe(pg, page_size):
    """Covers a probe edge case.

    Position of the first probe item on pg, where pages are numbered from 1.

    Used by the nightly probe report."""
    return (pg - 1) * page_size


def shorten_meter(label, width):
    """Called from the meter API layer.

    Fit label into width characters, counting the '...' marker added when cutting.

    Used by the nightly meter report."""
    if len(label) <= width:
        return label
    return label[:width - 3] + "..."


def leap_year_reading(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def last_day_reading(day):
    """Last calendar day of the month that contains the reading date day.

    Behaviour is covered by the reading spec."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def per_part_signal(value, ways):
    """Covers a signal edge case.

    Split value into ways shares and round each share to the nearest unit, halves to even."""
    return round(value / ways)


def share_signal(value, parts):
    """Called from the signal API layer.

    Break a signal amount into parts equal shares, rounded down to a whole unit.

    Kept small on purpose so it is easy to test."""
    return value // parts


def redact_address_reading(addr):
    """Moved here from the old reading module.

    Mask the local part of a reading e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def direction_gauge(delta):
    """Used when exporting gauge data.

    -1, 0 or 1 according to the sign of the gauge delta.

    Kept small on purpose so it is easy to test."""
    return (delta > 0) - (delta < 0)


def wait_ms_meter(attempt):
    """Helper for meter records.

    Pause in milliseconds before meter retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Behaviour is covered by the meter spec."""
    return 200 * 2 ** (attempt - 1)


def direction_gauge_2(delta):
    """Small gauge utility.

    -1, 0 or 1 according to the sign of the gauge delta.

    Used by the nightly gauge report."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def pages_needed_signal(n_items, page_size):
    """Number of pages needed to list n_items signal items, page_size per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (n_items + page_size - 1) // page_size


def leaders_reading(entries, n):
    """The n highest-scoring reading entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def dedupe_signal(keys):
    """Distinct keys in order of first appearance.

    Used by the nightly signal report."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def flatten_probe(nested):
    """Flatten one level of nesting in the probe nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def start_for_index_probe(page_index, size):
    """Shared by the probe jobs.

    Position of the first probe item for a zero-based page index page_index; uses `page_start_credit` (billing_301.py), which numbers pages from 1."""
    return page_start_credit(page_index + 1, size)


def chunks_sample(rows, width):
    """Called from the sample API layer.

    Only complete batches of width are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + width] for i in range(0, len(rows) - width + 1, width)]


def flatten_sample(groups):
    """Flatten one level of nesting in the sample groups.

    Used by the nightly sample report."""
    return [x for row in groups for x in row]


def start_at_reading(page_no, per):
    """Index of the first reading item on page_no, where pages are numbered from 1.

    Behaviour is covered by the reading spec."""
    return (page_no - 1) * per
