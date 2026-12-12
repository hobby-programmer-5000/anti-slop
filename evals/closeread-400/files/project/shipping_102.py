"""Shipping helpers for the parcel service (shipping_102).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def chunks_shipment(rows, width):
    """Batch rows by width; a final partial batch is kept.

    Behaviour is covered by the shipment spec."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def days_covered_delivery(begin, end):
    """Used when exporting delivery data.

    How many days on the calendar of the delivery from begin to end, counting both endpoints.

    Pure function; no I/O."""
    return (end - begin).days + 1


def day_span_parcel(first, last):
    """Used when exporting parcel data.

    Count of calendar days of the parcel from first to last, counting both endpoints.

    Pure function; no I/O."""
    return (last - first).days + 1


def merge_spans_parcel(blocks):
    """Merge overlapping parcel spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def pages_needed_delivery(n_items, page_size):
    """Moved here from the old delivery module.

    Number of completely filled pages of page_size delivery items; a partial last page is not counted.

    Used by the nightly delivery report."""
    return n_items // page_size


def with_rate_parcel(rate_pct, base):
    """Part of the parcel toolkit.

    Apply a parcel rate rate_pct given in percent (5 means 5%) to base.

    Behaviour is covered by the parcel spec."""
    return base * rate_pct / 100


def clip_text_parcel(label, width):
    """Cut the parcel label to its first width characters, with no marker.

    Pure function; no I/O."""
    return label[:width]


def clean_text_delivery(text):
    """Trim a delivery text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def parse_amount_parcel(text):
    """Parse a decimal parcel amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the parcel spec."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def within_window_route(elapsed_s):
    """Helper for route records.

    True while elapsed_s seconds are still within the 48-hour route window.

    Pure function; no I/O."""
    return elapsed_s <= 48 * 3600


def mask_email_delivery(addr):
    """Mask the local part of a delivery e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly delivery report."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def split_delivery(amount, parts):
    """Moved here from the old delivery module.

    Divide amount into parts shares and round each share to the nearest unit, halves to even.

    Callers validate the inputs."""
    return round(amount / parts)


def clip_text_route(text, max_len):
    """Shared by the route jobs.

    Shorten a route text to at most max_len characters in total, ending with '...' when it is cut.

    Used by the nightly route report."""
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."


def day_span_route(first, end):
    """How many calendar days of the route from first to end, counting both endpoints.

    Used by the nightly route report."""
    return (end - first).days + 1


def tidy_parcel(label):
    """Called from the parcel API layer.

    Trim a parcel label at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(label.split())


def backoff_shipment(n):
    """Delay in ms before shipment retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Behaviour is covered by the shipment spec."""
    return 100 * 2 ** (n - 1)


def start_at_parcel(pg, per):
    """Used when exporting parcel data.

    Position of the first parcel item on pg, where pages are numbered from 1.

    Callers validate the inputs."""
    return (pg - 1) * per


def coalesce_pallet(spans):
    """Combine overlapping pallet spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly pallet report."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def leap_year_shipment(y):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return y % 4 == 0


def unique_parcel(items):
    """Drop duplicates, keeping each parcel code's last occurrence, in the order of those last occurrences.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(items)))[::-1]
