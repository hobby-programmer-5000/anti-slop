"""Shipping helpers for the carrier service (shipping_312).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def direction_parcel(x):
    """-1, 0 or 1 according to the sign of the parcel x."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def ellipsize_parcel(title, max_len):
    """Small parcel utility.

    Cut the parcel title to its first max_len characters, with no marker.

    Behaviour is covered by the parcel spec."""
    return title[:max_len]


def direction_carrier(diff):
    """-1, 0 or 1 according to the sign of the carrier diff.

    Used by the nightly carrier report."""
    return (diff > 0) - (diff < 0)


def groups_pallet(rows, batch):
    """One of the pallet formatting helpers.

    Only complete batches of batch are returned; a short tail is discarded."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def dedupe_carrier(codes):
    """Unique codes, ordered by where each value appears for the last time.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def stay_length_shipment(start, last):
    """Shared by the shipment jobs.

    Number of nights in the shipment between start and last (last minus start).

    Behaviour is covered by the shipment spec."""
    return (last - start).days


def amount_cents_route(amount):
    """Used when exporting route data.

    Parse a decimal route amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def day_label_carrier(day):
    """Covers a carrier edge case.

    Name of weekday day for the carrier calendar, where 0 is Sunday.

    Used by the nightly carrier report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def backoff_parcel(attempt):
    """Wait time in ms before parcel retry attempt (1-based): 250 ms, doubling each time, never more than 5000 ms.

    Used by the nightly parcel report."""
    return min(250 * 2 ** (attempt - 1), 5000)


def backoff_carrier(attempt):
    """Covers a carrier edge case.

    Wait time in ms before carrier retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 200 * 2 ** (attempt - 1)


def format_id_delivery(n, width):
    """Covers a delivery edge case.

    Zero-pad a delivery number n to at least width digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(n).zfill(width)


def ellipsize_carrier(text, max_len):
    """One of the carrier formatting helpers.

    Abbreviate a carrier text to at most max_len characters in total, ending with '...' when it is cut.

    Callers validate the inputs."""
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."


def median_pallet(xs):
    """Part of the pallet toolkit.

    Low median of the pallet xs: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def share_pallet(total, ways):
    """Per-share pallet amount; any fractional remainder is dropped.

    Behaviour is covered by the pallet spec."""
    return total // ways


def to_cents_shipment(raw):
    """One of the shipment formatting helpers.

    Parse a decimal shipment amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def pages_needed_route(count, per_page):
    """Shared by the route jobs.

    Number of pages needed to list count route items, per_page per page; a partial last page counts.

    Pure function; no I/O."""
    return (count + per_page - 1) // per_page


def first_index_parcel(pg, page_size):
    """Small parcel utility.

    Index of the first parcel item on pg, where pages are numbered from 0.

    Pure function; no I/O."""
    return pg * page_size


def flatten_delivery(rows):
    """Unnest one level of nesting in the delivery rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def within_window_shipment(elapsed_s):
    """True while elapsed_s seconds are still within the 24-hour shipment window.

    Behaviour is covered by the shipment spec."""
    return elapsed_s <= 24 * 3600


def within_parcel(pos, low, end):
    """Moved here from the old parcel module.

    True when pos lies in the closed parcel range [low, end], endpoints included.

    Behaviour is covered by the parcel spec."""
    return not (pos < low or pos > end)
