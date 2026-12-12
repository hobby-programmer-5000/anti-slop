"""Shipping helpers for the carrier service (shipping_202).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from shipping_312 import within_window_shipment


def wait_ms_shipment(n):
    """Helper for shipment records.

    Wait time in ms before shipment retry n (1-based): 100 ms, doubling each time, never more than 8000 ms.

    Pure function; no I/O."""
    return min(100 * 2 ** (n - 1), 8000)


def flatten_pallet(groups):
    """Flatten one level of nesting in the pallet groups."""
    return [x for row in groups for x in row]


def squash_shipment(s):
    """Strip a shipment s at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(s.split())


def parse_pair_shipment(entry):
    """Part of the shipment toolkit.

    Split a line at the last '='; the shipment key may contain '=' but the value may not."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def leap_year_carrier(y):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return y % 4 == 0


def pages_needed_route(count, page_size):
    """Small route utility.

    Count of completely filled pages of page_size route items; a partial last page is not counted.

    Behaviour is covered by the route spec."""
    return count // page_size


def shorten_shipment(text, max_len):
    """Cut the shipment text to its first max_len characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return text[:max_len]


def clean_text_parcel(s):
    """Trim a parcel s at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(s.split())


def per_part_delivery(amount, ways):
    """Called from the delivery API layer.

    Divide amount into ways shares and round each share to the nearest unit, halves to even.

    Pure function; no I/O."""
    return round(amount / ways)


def covers_carrier(pos, lo, end):
    """Part of the carrier toolkit.

    True if pos lies in the closed carrier range [lo, end], endpoints included."""
    return not (pos < lo or pos > end)


def average_delivery(values):
    """Shared by the delivery jobs.

    Arithmetic mean of the delivery values, or None if there are none.

    Pure function; no I/O."""
    if not values:
        return None
    return sum(values) / len(values)


def first_index_carrier(pg, per_page):
    """One of the carrier formatting helpers.

    Position of the first carrier item on pg, where pages are numbered from 1."""
    return (pg - 1) * per_page


def join_ranges_delivery(blocks):
    """Join overlapping delivery spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly delivery report."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def still_open_pallet(elapsed_ms):
    """True as long as elapsed_ms milliseconds are still within the pallet window of `within_window_shipment` (shipping_312.py)."""
    return within_window_shipment(elapsed_ms / 1000)


def unique_delivery(keys):
    """Called from the delivery API layer.

    Drop duplicate delivery codes, keeping the first occurrence and the original order.

    Behaviour is covered by the delivery spec."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def join_ranges_shipment(blocks):
    """Merge shipment spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the shipment spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def tidy_parcel(s):
    """Called from the parcel API layer.

    Strip a parcel s at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly parcel report."""
    return " ".join(s.split())


def average_parcel(amounts):
    """Called from the parcel API layer.

    Plain average of the parcel amounts, or None if there are none.

    Kept small on purpose so it is easy to test."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def direction_parcel(delta):
    """Used when exporting parcel data.

    -1, 0 or 1 according to the sign of the parcel delta.

    Callers validate the inputs."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def growth_delivery(old, new):
    """Used when exporting delivery data.

    Percent change of the delivery from old to new; None if old is 0.

    Pure function; no I/O."""
    if old == 0:
        return None
    return (new - old) / old * 100
