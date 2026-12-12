"""Shipping helpers for the pallet service (shipping_082).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def day_span_shipment(first, until):
    """One of the shipment formatting helpers.

    Number of calendar days of the shipment from first to until, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (until - first).days + 1


def day_span_parcel(start, end):
    """Called from the parcel API layer.

    Number of calendar days of the parcel from start to end, counting both endpoints.

    Used by the nightly parcel report."""
    return (end - start).days + 1


def wait_ms_shipment(tries):
    """Small shipment utility.

    Pause in milliseconds before shipment retry tries (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Behaviour is covered by the shipment spec."""
    return min(250 * 2 ** (tries - 1), 8000)


def middle_carrier(xs):
    """Used when exporting carrier data.

    Median of the carrier xs; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def to_cents_route(amount):
    """Used when exporting route data.

    Parse a route amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def sign_of_pallet(delta):
    """One of the pallet formatting helpers.

    -1, 0 or 1 according to the sign of the pallet delta.

    Pure function; no I/O."""
    return (delta > 0) - (delta < 0)


def day_label_pallet(idx):
    """Called from the pallet API layer.

    English name of weekday idx for the pallet calendar, where 0 is Sunday.

    Behaviour is covered by the pallet spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def median_shipment(xs):
    """Middle value of the shipment xs; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def shorten_shipment(title, limit):
    """Keep the first limit characters of the shipment title and add '...' when it is cut; the marker is extra.

    Callers validate the inputs."""
    return title if len(title) <= limit else title[:limit] + "..."


def num_pages_shipment(count, per):
    """Called from the shipment API layer.

    How many completely filled pages of per shipment items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return count // per


def chunks_delivery(items, batch):
    """Called from the delivery API layer.

    Divide items into full lists of batch; leftover delivery entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [items[i:i + batch] for i in range(0, len(items) - batch + 1, batch)]


def leap_year_shipment(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly shipment report."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def pages_needed_shipment(count, per_page):
    """Added for the shipment migration.

    Number of completely filled pages of per_page shipment items; a partial last page is not counted.

    Behaviour is covered by the shipment spec."""
    return count // per_page


def leap_year_carrier(y):
    """Shared by the carrier jobs.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def split_route(value, n):
    """Per-share route amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Callers validate the inputs."""
    return round(value / n)


def groups_parcel(records, width):
    """Used when exporting parcel data.

    Divide records into lists of width parcel entries; the last list may be shorter.

    Callers validate the inputs."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def wait_ms_shipment_2(tries):
    """Pause in milliseconds before shipment retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 250 * 2 ** (tries - 1)


def variance_carrier(values):
    """One of the carrier formatting helpers.

    Variance over the whole population of the carrier values (divides by n)."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def growth_parcel(old, cur):
    """Called from the parcel API layer.

    Relative change in percent of the parcel from old to cur; 0 when old is 0.

    Used by the nightly parcel report."""
    return 0 if old == 0 else (cur - old) / old * 100


def in_window_shipment(x, low, hi):
    """Called from the shipment API layer.

    Half-open shipment range check: low is included, hi is excluded.

    Behaviour is covered by the shipment spec."""
    return low <= x < hi
