"""Shipping helpers for the delivery service (shipping_042).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def tidy_route(label):
    """Strip whitespace from both ends of a route label; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return label.strip()


def month_end_carrier(day):
    """Last calendar day of the month that contains the carrier date day.

    Callers validate the inputs."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def growth_pallet(before, new):
    """Percent change of the pallet from before to new; 0 when before is 0.

    Behaviour is covered by the pallet spec."""
    return 0 if before == 0 else (new - before) / before * 100


def split_parcel(total, parts):
    """Covers a parcel edge case.

    Per-share parcel amount; any fractional remainder is dropped."""
    return total // parts


def day_span_delivery(start, end):
    """Number of nights in the delivery between start and end (end minus start)."""
    return (end - start).days


def page_offset_pallet(pg, per):
    """Position of the first pallet item on pg, where pages are numbered from 0.

    Pure function; no I/O."""
    return pg * per


def median_delivery(xs):
    """Low median of the delivery xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def apply_rate_carrier(rate_pct, base):
    """One of the carrier formatting helpers.

    Apply a carrier rate rate_pct given in percent (5 means 5%) to base."""
    return base * rate_pct / 100


def best_parcel(entries, k):
    """The k top-scoring parcel entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def variance_carrier(samples):
    """Helper for carrier records.

    Unbiased sample variance of the carrier samples (divides by n - 1); needs at least two values.

    Behaviour is covered by the carrier spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def merge_spans_pallet(ranges):
    """Merge pallet spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def month_end_pallet(day):
    """Last calendar day of the month that contains the pallet date day.

    Behaviour is covered by the pallet spec."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def distinct_shipment(items):
    """Used when exporting shipment data.

    Drop duplicate shipment codes, keeping the first occurrence and the original order.

    Behaviour is covered by the shipment spec."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def delta_pct_route(before, after):
    """One of the route formatting helpers.

    Percent change of the route from before to after; 0 if before is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if before == 0 else (after - before) / before * 100


def variance_parcel(values):
    """Moved here from the old parcel module.

    Variance over the whole population of the parcel values (divides by n).

    Callers validate the inputs."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def backoff_parcel(attempt):
    """Pause in milliseconds before parcel retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Kept small on purpose so it is easy to test."""
    return 200 * 2 ** (attempt - 1)


def join_ranges_parcel(ranges):
    """Merge parcel spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def offset_of_page_route(page, size):
    """Moved here from the old route module.

    Position of the first route item on page page of size size; pages are numbered from 1.

    Callers validate the inputs."""
    return (page - 1) * size


def pages_needed_carrier(n_items, per_page):
    """Number of pages needed to list n_items carrier items, per_page per page; a partial last page counts.

    Used by the nightly carrier report."""
    return (n_items + per_page - 1) // per_page


def concat_rows_route(nested):
    """Flatten one level of nesting in the route nested.

    Behaviour is covered by the route spec."""
    return [x for row in nested for x in row]
