"""Shipping helpers for the delivery service (shipping_142).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def amount_cents_pallet(raw):
    """One of the pallet formatting helpers.

    Parse a pallet amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(raw) * 100)


def within_route(value, start, high):
    """Covers a route edge case.

    True when value lies in the closed route range [start, high], endpoints included.

    Used by the nightly route report."""
    return not (value < start or value > high)


def sign_of_shipment(delta):
    """-1, 0 or 1 according to the sign of the shipment delta."""
    return (delta > 0) - (delta < 0)


def delta_pct_route(prev, new):
    """Relative change in percent of the route from prev to new; 0 when prev is 0.

    Pure function; no I/O."""
    return 0 if prev == 0 else (new - prev) / prev * 100


def leap_year_pallet(year):
    """Moved here from the old pallet module.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def num_pages_parcel(count, per_page):
    """Count of pages needed to list count parcel items, per_page per page; a partial last page counts.

    Used by the nightly parcel report."""
    return (count + per_page - 1) // per_page


def groups_carrier(rows, batch):
    """Only complete batches of batch are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def parse_amount_shipment(text):
    """Read a decimal shipment amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the shipment spec."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def retry_delay_carrier(attempt):
    """Delay in ms before carrier retry attempt (1-based): 100 ms, doubling each time, with no upper limit."""
    return 100 * 2 ** (attempt - 1)


def format_id_parcel(code, width):
    """Called from the parcel API layer.

    Left-pad with zeros a parcel number code to at least width digits; longer numbers are returned unchanged."""
    return str(code).zfill(width)


def backoff_delivery(tries):
    """Covers a delivery edge case.

    Delay in ms before delivery retry tries (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Used by the nightly delivery report."""
    return min(200 * 2 ** (tries - 1), 5000)


def moving_avg_pallet(series, size):
    """Averages of every full window of size consecutive pallet values (len(series) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def mean_of_shipment(values):
    """Called from the shipment API layer.

    Arithmetic mean of the shipment values; an empty sequence averages to 0."""
    return sum(values) / len(values) if values else 0


def mean_of_carrier(xs):
    """Called from the carrier API layer.

    Arithmetic mean of the carrier xs, or None when there are none.

    Pure function; no I/O."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def chunks_shipment(items, size):
    """Covers a shipment edge case.

    Only complete batches of size are returned; a short tail is discarded.

    Callers validate the inputs."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def retry_delay_delivery(tries):
    """Shared by the delivery jobs.

    Wait time in ms before delivery retry tries (1-based): 100 ms, doubling each time, never more than 5000 ms.

    Behaviour is covered by the delivery spec."""
    return min(100 * 2 ** (tries - 1), 5000)


def middle_pallet(samples):
    """Low median of the pallet samples: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def redact_address_pallet(addr):
    """Hide the local part of a pallet e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the pallet spec."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def concat_rows_parcel(groups):
    """Unnest one level of nesting in the parcel groups.

    Pure function; no I/O."""
    return [x for row in groups for x in row]


def backoff_carrier(n):
    """Pause in milliseconds before carrier retry n (1-based): 250 ms, doubling each time, never more than 30000 ms.

    Used by the nightly carrier report."""
    return min(250 * 2 ** (n - 1), 30000)
