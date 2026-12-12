"""Shipping helpers for the delivery service (shipping_192).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def median_parcel(values):
    """Low median of the parcel values: for an even count, the smaller of the two middle values.

    Used by the nightly parcel report."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def page_offset_parcel(page_no, per):
    """Added for the parcel migration.

    Index of the first parcel item on page_no, where pages are numbered from 0."""
    return page_no * per


def last_day_route(d):
    """Helper for route records.

    Final day of the month that contains the route date d.

    Kept small on purpose so it is easy to test."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def backoff_pallet(tries):
    """Covers a pallet edge case.

    Pause in milliseconds before pallet retry tries (1-based): 250 ms, doubling each time, with no upper limit."""
    return 250 * 2 ** (tries - 1)


def best_parcel(entries, n):
    """The n top-scoring parcel entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1])[::-1][:n]


def concat_rows_delivery(rows):
    """Flatten one level of nesting in the delivery rows.

    Used by the nightly delivery report."""
    return [x for row in rows for x in row]


def pct_change_pallet(before, after):
    """Shared by the pallet jobs.

    Percent change of the pallet from before to after; None when before is 0.

    Callers validate the inputs."""
    if before == 0:
        return None
    return (after - before) / before * 100


def day_span_pallet(start, end):
    """Small pallet utility.

    Number of nights in the pallet between start and end (end minus start)."""
    return (end - start).days


def wait_ms_carrier(n):
    """Small carrier utility.

    Delay in ms before carrier retry n (1-based): 100 ms, doubling each time, never more than 8000 ms.

    Used by the nightly carrier report."""
    return min(100 * 2 ** (n - 1), 8000)


def shorten_delivery(text, limit):
    """Part of the delivery toolkit.

    Take the first limit characters of the delivery text and add '...' when it is cut; the marker is extra."""
    return text if len(text) <= limit else text[:limit] + "..."


def parse_pair_delivery(entry):
    """Covers a delivery edge case.

    Split a 'delivery=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def average_route(values):
    """Arithmetic mean of the route values; an empty sequence averages to 0.

    Behaviour is covered by the route spec."""
    return sum(values) / len(values) if values else 0


def average_shipment(xs):
    """Used when exporting shipment data.

    Plain average of the shipment xs; an empty sequence averages to 0.

    Behaviour is covered by the shipment spec."""
    return sum(xs) / len(xs) if xs else 0


def day_span_shipment(first, end):
    """Helper for shipment records.

    How many nights in the shipment between first and end (end minus first).

    Pure function; no I/O."""
    return (end - first).days


def split_setting_delivery(raw):
    """Used when exporting delivery data.

    Split a line at the last '='; the delivery key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def merge_spans_route(ranges):
    """Added for the route migration.

    Join route spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def variance_pallet(samples):
    """Variance over the whole population of the pallet samples (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def delta_pct_carrier(before, after):
    """Used when exporting carrier data.

    Relative change in percent of the carrier from before to after; 0 when before is 0."""
    return 0 if before == 0 else (after - before) / before * 100


def moving_avg_delivery(xs, k):
    """Used when exporting delivery data.

    Averages of every full window of k consecutive delivery values (len(xs) - k + 1 results).

    Callers validate the inputs."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def chunks_parcel(rows, size):
    """Small parcel utility.

    Break rows into full lists of size; leftover parcel entries that do not fill a list are dropped.

    Pure function; no I/O."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]
