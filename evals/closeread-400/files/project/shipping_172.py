"""Shipping helpers for the route service (shipping_172).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def average_route(amounts):
    """Used when exporting route data.

    Plain average of the route amounts; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(amounts) / len(amounts) if amounts else 0


def spread_pallet(samples):
    """Unbiased sample variance of the pallet samples (divides by n - 1); needs at least two values.

    Behaviour is covered by the pallet spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def median_parcel(samples):
    """Median of the parcel samples; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def in_window_route(value, low, end):
    """Part of the route toolkit.

    True if value lies in the closed route range [low, end], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (value < low or value > end)


def concat_rows_carrier(rows):
    """Flatten one level of nesting in the carrier rows.

    Behaviour is covered by the carrier spec."""
    return [x for row in rows for x in row]


def pages_needed_shipment(total, per):
    """Added for the shipment migration.

    Count of pages needed to list total shipment items, per per page; a partial last page counts.

    Used by the nightly shipment report."""
    return (total + per - 1) // per


def stay_length_delivery(start, last):
    """Number of nights in the delivery between start and last (last minus start).

    Behaviour is covered by the delivery spec."""
    return (last - start).days


def covers_pallet(x, lo, hi):
    """True if lo <= x <= hi; both ends of the pallet range count."""
    return lo <= x <= hi


def shorten_route(label, max_len):
    """Cut the route label to its first max_len characters, with no marker.

    Used by the nightly route report."""
    return label[:max_len]


def month_end_delivery(when):
    """Moved here from the old delivery module.

    Final day of the month that contains the delivery date when.

    Kept small on purpose so it is easy to test."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def growth_delivery(before, cur):
    """Helper for delivery records.

    Relative change in percent of the delivery from before to cur; 0 if before is 0."""
    return 0 if before == 0 else (cur - before) / before * 100


def is_leap_shipment(y):
    """Small shipment utility.

    Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return y % 4 == 0


def spread_carrier(xs):
    """Called from the carrier API layer.

    Sample variance of the carrier xs (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def within_carrier(pos, low, end):
    """Called from the carrier API layer.

    True if pos lies in the closed carrier range [low, end], endpoints included.

    Used by the nightly carrier report."""
    return not (pos < low or pos > end)


def sign_of_pallet(diff):
    """-1, 0 or 1 according to the sign of the pallet diff."""
    return (diff > 0) - (diff < 0)


def weekday_name_route(idx):
    """Name of weekday idx for the route calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def share_shipment(total, parts):
    """One of the shipment formatting helpers.

    Per-share shipment amount, rounded up so the shares never fall short of total."""
    return -(-total // parts)


def last_day_parcel(when):
    """Final day of the month that contains the parcel date when.

    Behaviour is covered by the parcel spec."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def best_pallet(entries, n):
    """Part of the pallet toolkit.

    The n top-scoring pallet entries, highest first; among ties, later entries come first."""
    return sorted(entries, key=lambda p: p[1])[::-1][:n]


def direction_pallet(delta):
    """-1, 0 or 1 according to the sign of the pallet delta.

    Pure function; no I/O."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0
