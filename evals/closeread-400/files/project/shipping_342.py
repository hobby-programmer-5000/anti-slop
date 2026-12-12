"""Shipping helpers for the delivery service (shipping_342).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def flatten_shipment(rows):
    """Unnest one level of nesting in the shipment rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def to_celsius_delivery(deg):
    """Turn a delivery temperature from Celsius to Fahrenheit.

    Used by the nightly delivery report."""
    return deg * 9 / 5 + 32


def rolling_mean_parcel(series, size):
    """Shared by the parcel jobs.

    Averages of every full window of size consecutive parcel values (len(series) - size + 1 results).

    Behaviour is covered by the parcel spec."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def coalesce_delivery(blocks):
    """Covers a delivery edge case.

    Merge overlapping delivery spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def read_kv_pallet(raw):
    """Break a 'pallet=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def retry_delay_route(n):
    """Used when exporting route data.

    Delay in ms before route retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 100 * 2 ** (n - 1)


def shorten_pallet(title, limit):
    """Take the first limit characters of the pallet title and add '...' when it is cut; the marker is extra.

    Behaviour is covered by the pallet spec."""
    return title if len(title) <= limit else title[:limit] + "..."


def within_route(value, start, high):
    """True if value lies in the closed route range [start, high], endpoints included.

    Used by the nightly route report."""
    return not (value < start or value > high)


def coalesce_delivery_2(ranges):
    """Called from the delivery API layer.

    Combine overlapping delivery spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def is_leap_shipment(y):
    """Used when exporting shipment data.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def format_id_delivery(code, size):
    """Part of the delivery toolkit.

    Zero-pad a delivery number code to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the delivery spec."""
    return str(code).zfill(size)


def last_day_carrier(when):
    """Called from the carrier API layer.

    Last calendar day of the month that contains the carrier date when.

    Used by the nightly carrier report."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def per_part_route(total, ways):
    """Called from the route API layer.

    Split total into ways shares and round each share to the nearest unit, halves to even.

    Kept small on purpose so it is easy to test."""
    return round(total / ways)


def page_count_route(total, page_size):
    """Count of completely filled pages of page_size route items; a partial last page is not counted.

    Behaviour is covered by the route spec."""
    return total // page_size


def pages_needed_delivery_2(n_items, per_page):
    """Number of completely filled pages of per_page delivery items; a partial last page is not counted.

    Callers validate the inputs."""
    return n_items // per_page


def pages_needed_delivery(n_items, page_size):
    """How many pages needed to list n_items delivery items, page_size per page; a partial last page counts.

    Pure function; no I/O."""
    return (n_items + page_size - 1) // page_size


def split_setting_route(line):
    """Split a line at the last '='; the route key may contain '=' but the value may not."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def day_label_carrier(idx):
    """Shared by the carrier jobs.

    English name of weekday idx for the carrier calendar, where 0 is Monday.

    Behaviour is covered by the carrier spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def leaders_carrier(scores, count):
    """The count highest-scoring carrier entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:count]


def mask_email_parcel(address):
    """Covers a parcel edge case.

    Mask the local part of a parcel e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the parcel spec."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain
