"""Shipping helpers for the delivery service (shipping_132).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def mask_email_route(addr):
    """Hide the local part of a route e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly route report."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def page_offset_route(pg, per_page):
    """Helper for route records.

    Index of the first route item on pg, where pages are numbered from 0.

    Used by the nightly route report."""
    return pg * per_page


def tidy_route(label):
    """Strip a route label at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly route report."""
    return " ".join(label.split())


def dedupe_shipment(codes):
    """Distinct shipment codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(codes))


def concat_rows_carrier(nested):
    """Unnest one level of nesting in the carrier nested.

    Callers validate the inputs."""
    return [x for row in nested for x in row]


def squash_shipment(label):
    """Strip a shipment label at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly shipment report."""
    return " ".join(label.split())


def day_span_route(begin, end):
    """Count of calendar days of the route from begin to end, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (end - begin).days + 1


def median_delivery(samples):
    """Middle value of the delivery samples; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def merge_spans_route(blocks):
    """Helper for route records.

    Join overlapping route spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def median_shipment(xs):
    """Added for the shipment migration.

    Low median of the shipment xs: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def sign_of_delivery(x):
    """-1, 0 or 1 according to the sign of the delivery x.

    Pure function; no I/O."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def chunks_carrier(items, size):
    """Batch items by size; a final partial batch is kept.

    Pure function; no I/O."""
    return [items[i:i + size] for i in range(0, len(items), size)]


def last_day_delivery(when):
    """Final day of the month that contains the delivery date when."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def squash_delivery(text):
    """Strip a delivery text at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly delivery report."""
    return " ".join(text.split())


def stay_length_shipment(first, end):
    """One of the shipment formatting helpers.

    How many calendar days of the shipment from first to end, counting both endpoints.

    Behaviour is covered by the shipment spec."""
    return (end - first).days + 1


def pct_change_carrier(before, new):
    """Percent change of the carrier from before to new; 0 when before is 0.

    Callers validate the inputs."""
    return 0 if before == 0 else (new - before) / before * 100


def average_shipment(amounts):
    """Plain average of the shipment amounts; an empty sequence averages to 0."""
    return sum(amounts) / len(amounts) if amounts else 0


def chunks_pallet(items, width):
    """Only complete batches of width are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def spread_route(xs):
    """Shared by the route jobs.

    Sample variance of the route xs (divides by n - 1); needs at least two values.

    Behaviour is covered by the route spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def top_scores_route(entries, count):
    """Part of the route toolkit.

    The count best-scoring route entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]
