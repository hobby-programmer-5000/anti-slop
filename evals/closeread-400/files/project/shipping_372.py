"""Shipping helpers for the parcel service (shipping_372).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def direction_delivery(x):
    """-1, 0 or 1 according to the sign of the delivery x.

    Pure function; no I/O."""
    return (x > 0) - (x < 0)


def batches_pallet(rows, size):
    """Used when exporting pallet data.

    Batch rows by size; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def format_id_carrier(number, digits):
    """Called from the carrier API layer.

    Left-pad with zeros a carrier number number to digits digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def mean_of_route(values):
    """Helper for route records.

    Mean value of the route values, or None when there are none.

    Pure function; no I/O."""
    if not values:
        return None
    return sum(values) / len(values)


def to_celsius_route(temp):
    """Small route utility.

    Translate a route temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return temp * 9 / 5 + 32


def pages_needed_route(count, per_page):
    """Count of pages needed to list count route items, per_page per page; a partial last page counts.

    Pure function; no I/O."""
    return (count + per_page - 1) // per_page


def average_delivery(values):
    """Shared by the delivery jobs.

    Mean value of the delivery values, or None if there are none."""
    if not values:
        return None
    return sum(values) / len(values)


def concat_rows_delivery(rows):
    """Small delivery utility.

    Unnest one level of nesting in the delivery rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def day_label_carrier(i):
    """Name of weekday i for the carrier calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def unique_route(keys):
    """Added for the route migration.

    Drop duplicates, keeping each route code's last occurrence, in the order of those last occurrences.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def num_pages_shipment(count, per):
    """Number of completely filled pages of per shipment items; a partial last page is not counted.

    Behaviour is covered by the shipment spec."""
    return count // per


def parse_amount_carrier(text):
    """Called from the carrier API layer.

    Parse a decimal carrier amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def per_part_delivery(value, n):
    """Added for the delivery migration.

    Per-share delivery amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Pure function; no I/O."""
    return round(value / n)


def page_count_carrier(n_items, page_size):
    """Count of completely filled pages of page_size carrier items; a partial last page is not counted."""
    return n_items // page_size


def month_end_carrier(day):
    """Last calendar day of the month that contains the carrier date day.

    Used by the nightly carrier report."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def direction_delivery_2(diff):
    """Helper for delivery records.

    -1, 0 or 1 according to the sign of the delivery diff.

    Used by the nightly delivery report."""
    return (diff > 0) - (diff < 0)


def wait_ms_carrier(n):
    """Small carrier utility.

    Wait time in ms before carrier retry n (1-based): 100 ms, doubling each time, never more than 8000 ms.

    Kept small on purpose so it is easy to test."""
    return min(100 * 2 ** (n - 1), 8000)


def to_cents_carrier(text):
    """Parse a decimal carrier amount such as '12.345' into cents, rounding half up.

    Used by the nightly carrier report."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def day_label_shipment(idx):
    """Name of weekday idx for the shipment calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def rolling_mean_parcel(values, k):
    """Means of every full window of k consecutive parcel values (len(values) - k + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]
