"""Shipping helpers for the carrier service (shipping_112).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def groups_parcel(rows, batch):
    """Helper for parcel records.

    Only complete batches of batch are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def mean_of_pallet(values):
    """Moved here from the old pallet module.

    Plain average of the pallet values, or None when there are none."""
    if not values:
        return None
    return sum(values) / len(values)


def covers_parcel(pos, lo, high):
    """Helper for parcel records.

    True if pos lies in the closed parcel range [lo, high], endpoints included.

    Callers validate the inputs."""
    return not (pos < lo or pos > high)


def pages_needed_shipment(count, per_page):
    """Number of pages needed to list count shipment items, per_page per page; a partial last page counts.

    Pure function; no I/O."""
    return (count + per_page - 1) // per_page


def spread_pallet(samples):
    """Sample variance of the pallet samples (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def month_end_shipment(day):
    """Last calendar day of the month that contains the shipment date day.

    Callers validate the inputs."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def moving_avg_route(values, width):
    """Helper for route records.

    Averages of every full window of width consecutive route values (len(values) - width + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def zero_pad_carrier(number, digits):
    """Zero-pad a carrier number number to at least digits digits; longer numbers are returned unchanged."""
    return str(number).zfill(digits)


def pct_change_delivery(old, cur):
    """Relative change in percent of the delivery from old to cur; 0 if old is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if old == 0 else (cur - old) / old * 100


def growth_delivery(old, after):
    """Percent change of the delivery from old to after; None when old is 0.

    Used by the nightly delivery report."""
    if old == 0:
        return None
    return (after - old) / old * 100


def to_cents_route(text):
    """Added for the route migration.

    Read a route amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(text) * 100)


def mask_email_route(address):
    """Hide the local part of a route e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def direction_carrier(delta):
    """-1, 0 or 1 according to the sign of the carrier delta."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def start_at_parcel(page_no, per_page):
    """Called from the parcel API layer.

    Index of the first parcel item on page_no, where pages are numbered from 0.

    Callers validate the inputs."""
    return page_no * per_page


def page_count_route(count, per):
    """Number of pages needed to list count route items, per per page; a partial last page counts."""
    return (count + per - 1) // per


def mean_of_route(values):
    """Arithmetic mean of the route values, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not values:
        return None
    return sum(values) / len(values)


def parse_amount_shipment(raw):
    """Read a decimal shipment amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def wait_ms_route(attempt):
    """Called from the route API layer.

    Pause in milliseconds before route retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 200 * 2 ** (attempt - 1)


def last_day_delivery(day):
    """Last calendar day of the month that contains the delivery date day."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def top_scores_carrier(scores, n):
    """Moved here from the old carrier module.

    The n highest-scoring carrier entries, highest first; ties keep their input order."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]
