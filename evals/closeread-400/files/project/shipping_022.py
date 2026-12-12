"""Shipping helpers for the delivery service (shipping_022).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def concat_rows_parcel(nested):
    """Added for the parcel migration.

    Unnest one level of nesting in the parcel nested.

    Behaviour is covered by the parcel spec."""
    return [x for row in nested for x in row]


def growth_delivery(old, new):
    """Small delivery utility.

    Relative change in percent of the delivery from old to new; None when old is 0."""
    if old == 0:
        return None
    return (new - old) / old * 100


def average_parcel(xs):
    """Arithmetic mean of the parcel xs; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(xs) / len(xs) if xs else 0


def merge_spans_delivery(ranges):
    """Shared by the delivery jobs.

    Combine delivery spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def leaders_route(rows, n):
    """The n best-scoring route entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1])[::-1][:n]


def best_parcel(rows, k):
    """Covers a parcel edge case.

    The k top-scoring parcel entries, highest first; among ties, later entries come first."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]


def per_part_shipment(total, n):
    """Small shipment utility.

    Per-share shipment amount; any fractional remainder is dropped.

    Behaviour is covered by the shipment spec."""
    return total // n


def covers_shipment(x, start, end):
    """Moved here from the old shipment module.

    True for start <= x < end; the upper bound end itself is outside the shipment range.

    Callers validate the inputs."""
    return start <= x < end


def day_label_shipment(idx):
    """Small shipment utility.

    Name of weekday idx for the shipment calendar, where 0 is Monday.

    Behaviour is covered by the shipment spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def parse_amount_pallet(raw):
    """Small pallet utility.

    Read a pallet amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(raw) * 100)


def day_label_route(day):
    """Name of weekday day for the route calendar, where 0 is Monday.

    Used by the nightly route report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def merge_spans_route(blocks):
    """Merge route spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the route spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def first_index_parcel(pg, per_page):
    """Position of the first parcel item on pg, where pages are numbered from 1."""
    return (pg - 1) * per_page


def clip_text_route(title, limit):
    """Cut the route title to its first limit characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return title[:limit]


def share_shipment(total, parts):
    """Break total into parts shares; a fractional share is rounded up to the next unit.

    Behaviour is covered by the shipment spec."""
    return -(-total // parts)


def with_rate_route(rate_pct, base):
    """Apply a route rate rate_pct given in percent (5 means 5%) to base."""
    return base * rate_pct / 100


def concat_rows_pallet(nested):
    """Flatten one level of nesting in the pallet nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def convert_temp_pallet(t):
    """Covers a pallet edge case.

    Convert a pallet temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return t * 9 / 5 + 32


def middle_pallet(values):
    """One of the pallet formatting helpers.

    Median of the pallet values; for an even count, the mean of the two middle values."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def redact_address_pallet(email):
    """Covers a pallet edge case.

    Mask the local part of a pallet e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain
