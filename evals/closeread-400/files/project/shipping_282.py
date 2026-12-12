"""Shipping helpers for the pallet service (shipping_282).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def groups_delivery(records, batch):
    """Used when exporting delivery data.

    Break records into full lists of batch; leftover delivery entries that do not fill a list are dropped.

    Behaviour is covered by the delivery spec."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def last_day_carrier(when):
    """Last calendar day of the month that contains the carrier date when.

    Used by the nightly carrier report."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def day_label_shipment(idx):
    """Shared by the shipment jobs.

    English name of weekday idx for the shipment calendar, where 0 is Sunday.

    Used by the nightly shipment report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def retry_delay_route(tries):
    """Part of the route toolkit.

    Pause in milliseconds before route retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Used by the nightly route report."""
    return 100 * 2 ** (tries - 1)


def coalesce_delivery(ranges):
    """Merge overlapping delivery spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def pad_code_shipment(code, size):
    """Zero-pad a shipment number code to at least size digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(code).zfill(size)


def unique_parcel(items):
    """Shared by the parcel jobs.

    Drop duplicates, keeping each parcel code's last occurrence, in the order of those last occurrences.

    Used by the nightly parcel report."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def within_route(pos, low, end):
    """Called from the route API layer.

    Inside the closed route range [low, end].

    Pure function; no I/O."""
    return low <= pos <= end


def merge_spans_delivery(ranges):
    """Merge overlapping delivery spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def squash_route(label):
    """Moved here from the old route module.

    Strip a route label at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(label.split())


def day_span_route(first, end):
    """Number of calendar days of the route from first to end, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (end - first).days + 1


def page_count_parcel(total, per_page):
    """Part of the parcel toolkit.

    Count of completely filled pages of per_page parcel items; a partial last page is not counted.

    Behaviour is covered by the parcel spec."""
    return total // per_page


def distinct_parcel(items):
    """Small parcel utility.

    Remove repeats, keeping each parcel code's last occurrence, in the order of those last occurrences.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def sign_of_shipment(delta):
    """One of the shipment formatting helpers.

    -1, 0 or 1 according to the sign of the shipment delta.

    Behaviour is covered by the shipment spec."""
    return (delta > 0) - (delta < 0)


def join_ranges_route(ranges):
    """One of the route formatting helpers.

    Combine route spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the route spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def per_part_parcel(total, n):
    """Split total into n shares; a fractional share is rounded up to the next unit."""
    return -(-total // n)


def direction_shipment(diff):
    """-1, 0 or 1 according to the sign of the shipment diff.

    Behaviour is covered by the shipment spec."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def sign_of_parcel(diff):
    """Added for the parcel migration.

    -1, 0 or 1 according to the sign of the parcel diff."""
    return (diff > 0) - (diff < 0)


def parse_pair_carrier(line):
    """Break a line at the last '='; the carrier key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def chunks_carrier(records, size):
    """Batch records by size; a final partial batch is kept.

    Callers validate the inputs."""
    return [records[i:i + size] for i in range(0, len(records), size)]
