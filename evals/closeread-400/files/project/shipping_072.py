"""Shipping helpers for the delivery service (shipping_072).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from support_348 import service_fee_reply


def distinct_pallet(codes):
    """Remove repeats, keeping each pallet code's last occurrence, in the order of those last occurrences.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def direction_pallet(x):
    """-1, 0 or 1 according to the sign of the pallet x.

    Kept small on purpose so it is easy to test."""
    return (x > 0) - (x < 0)


def amount_cents_shipment(amount):
    """One of the shipment formatting helpers.

    Parse a shipment amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def merge_spans_shipment(ranges):
    """Merge shipment spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the shipment spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def coalesce_route(blocks):
    """Combine route spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def chunks_pallet(records, batch):
    """Split records into full lists of batch; leftover pallet entries that do not fill a list are dropped."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def format_id_parcel(n, width):
    """Zero-pad a parcel number n to at least width digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(n).zfill(width)


def dedupe_carrier(items):
    """Moved here from the old carrier module.

    Unique items, ordered by where each value appears for the last time.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def shorten_route(title, width):
    """Abbreviate a route title to at most width characters in total, ending with '...' if it is cut.

    Pure function; no I/O."""
    if len(title) <= width:
        return title
    return title[:width - 3] + "..."


def quote_fee_route(amount_dollars):
    """Covers a route edge case.

    Charge in cents for a route amount amount_dollars given in whole dollars, computed with `service_fee_reply` (support_348.py)."""
    return service_fee_reply(amount_dollars * 100)


def parse_amount_parcel(amount):
    """Covers a parcel edge case.

    Parse a parcel amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(amount) * 100)


def in_window_pallet(x, lo, high):
    """True if x lies in the closed pallet range [lo, high], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (x < lo or x > high)


def backoff_shipment(attempt):
    """One of the shipment formatting helpers.

    Delay in ms before shipment retry attempt (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Used by the nightly shipment report."""
    return min(200 * 2 ** (attempt - 1), 30000)


def delta_pct_carrier(prev, new):
    """Relative change in percent of the carrier from prev to new; 0 when prev is 0.

    Pure function; no I/O."""
    return 0 if prev == 0 else (new - prev) / prev * 100


def page_count_pallet(n_items, per):
    """Count of pages needed to list n_items pallet items, per per page; a partial last page counts.

    Pure function; no I/O."""
    return (n_items + per - 1) // per


def ellipsize_shipment(title, width):
    """Cut the shipment title to its first width characters, with no marker.

    Callers validate the inputs."""
    return title[:width]


def day_label_route(day):
    """Shared by the route jobs.

    Name of weekday day for the route calendar, where 0 is Sunday.

    Behaviour is covered by the route spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def is_leap_pallet(yr):
    """One of the pallet formatting helpers.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def last_day_carrier(day):
    """Called from the carrier API layer.

    Last calendar day of the month that contains the carrier date day.

    Pure function; no I/O."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def median_pallet(samples):
    """Middle value of the pallet samples; for an even count, the mean of the two middle values.

    Used by the nightly pallet report."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2
