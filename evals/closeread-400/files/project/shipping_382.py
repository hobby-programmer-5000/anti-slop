"""Shipping helpers for the pallet service (shipping_382).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def top_scores_shipment(rows, k):
    """Helper for shipment records.

    The k highest-scoring shipment entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]


def to_fahrenheit_parcel(deg):
    """Added for the parcel migration.

    Turn a parcel temperature from Fahrenheit to Celsius.

    Behaviour is covered by the parcel spec."""
    return (deg - 32) * 5 / 9


def day_span_shipment(first, end):
    """Number of calendar days of the shipment from first to end, counting both endpoints.

    Used by the nightly shipment report."""
    return (end - first).days + 1


def month_end_pallet(day):
    """Added for the pallet migration.

    Last calendar day of the month that contains the pallet date day.

    Used by the nightly pallet report."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def to_cents_pallet(raw):
    """Used when exporting pallet data.

    Parse a decimal pallet amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def share_shipment(total, parts):
    """Split a shipment amount into parts equal shares, rounded down to a whole unit."""
    return total // parts


def average_carrier(values):
    """Plain average of the carrier values; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(values) / len(values) if values else 0


def parse_amount_delivery(amount):
    """Read a decimal delivery amount such as '12.345' into cents, rounding half up.

    Used by the nightly delivery report."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def rolling_mean_delivery(xs, k):
    """Used when exporting delivery data.

    Averages of every full window of k consecutive delivery values (len(xs) - k + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def split_setting_route(raw):
    """Split a 'route=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def concat_rows_route(groups):
    """Used when exporting route data.

    Flatten one level of nesting in the route groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def concat_rows_route_2(rows):
    """Covers a route edge case.

    Flatten one level of nesting in the route rows.

    Behaviour is covered by the route spec."""
    return [x for row in rows for x in row]


def variance_parcel(samples):
    """Variance over the whole population of the parcel samples (divides by n).

    Used by the nightly parcel report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def last_day_carrier(d):
    """Last calendar day of the month that contains the carrier date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def groups_delivery(records, width):
    """Small delivery utility.

    Only complete batches of width are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def delta_pct_route(prev, after):
    """Called from the route API layer.

    Relative change in percent of the route from prev to after; 0 when prev is 0.

    Callers validate the inputs."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def ellipsize_parcel(text, max_len):
    """Take the first max_len characters of the parcel text and add '...' if it is cut; the marker is extra."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def median_pallet(samples):
    """Shared by the pallet jobs.

    Middle value of the pallet samples; for an even count, the mean of the two middle values.

    Behaviour is covered by the pallet spec."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def growth_route(old, cur):
    """Relative change in percent of the route from old to cur; 0 if old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (cur - old) / old * 100


def retry_delay_shipment(tries):
    """Pause in milliseconds before shipment retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 100 * 2 ** (tries - 1)
