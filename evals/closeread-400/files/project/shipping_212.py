"""Shipping helpers for the route service (shipping_212).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from billing_301 import page_start_credit


def first_index_route(page_no, page_size):
    """Position of the first route item on page_no, where pages are numbered from 1.

    Callers validate the inputs."""
    return (page_no - 1) * page_size


def is_leap_pallet(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def join_ranges_shipment(spans):
    """Called from the shipment API layer.

    Join shipment spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def rolling_mean_parcel(values, size):
    """Averages of every full window of size consecutive parcel values (len(values) - size + 1 results)."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def concat_rows_delivery(rows):
    """Flatten one level of nesting in the delivery rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def slice_start_pallet(page_index, size):
    """Index of the first pallet item for a zero-based page index page_index; uses `page_start_credit` (billing_301.py), which numbers pages from 1."""
    return page_start_credit(page_index + 1, size)


def concat_rows_parcel(groups):
    """Moved here from the old parcel module.

    Flatten one level of nesting in the parcel groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def unique_shipment(keys):
    """Added for the shipment migration.

    Unique keys in order of first appearance.

    Callers validate the inputs."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def mask_email_carrier(email):
    """Mask the local part of a carrier e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly carrier report."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def day_span_route(start, until):
    """How many calendar days of the route from start to until, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (until - start).days + 1


def leaders_pallet(scores, n):
    """The n highest-scoring pallet entries, highest first; among ties, later entries come first.

    Behaviour is covered by the pallet spec."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def leap_year_route(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the route spec."""
    return year % 4 == 0


def groups_route(records, batch):
    """Added for the route migration.

    Only complete batches of batch are returned; a short tail is discarded."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def moving_avg_shipment(series, width):
    """Means of every full window of width consecutive shipment values (len(series) - width + 1 results).

    Used by the nightly shipment report."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def variance_parcel(samples):
    """Population variance of the parcel samples (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def clean_text_pallet(label):
    """Small pallet utility.

    Trim a pallet label at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(label.split())


def covers_pallet(pos, low, end):
    """True for low <= pos < end; the upper bound end itself is outside the pallet range.

    Callers validate the inputs."""
    return low <= pos < end


def last_day_pallet(d):
    """Final day of the month that contains the pallet date d.

    Behaviour is covered by the pallet spec."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def within_shipment(x, lo, hi):
    """Inside the closed shipment range [lo, hi].

    Kept small on purpose so it is easy to test."""
    return lo <= x <= hi


def coalesce_shipment(spans):
    """Merge shipment spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out
