"""Shipping helpers for the route service (shipping_032).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from library_350 import in_grace_catalog


def rolling_mean_shipment(xs, size):
    """Helper for shipment records.

    Means of every full window of size consecutive shipment values (len(xs) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def pages_needed_delivery(count, page_size):
    """Helper for delivery records.

    Number of completely filled pages of page_size delivery items; a partial last page is not counted.

    Behaviour is covered by the delivery spec."""
    return count // page_size


def pages_needed_parcel(n_items, per_page):
    """Count of completely filled pages of per_page parcel items; a partial last page is not counted.

    Callers validate the inputs."""
    return n_items // per_page


def leaders_delivery(entries, n):
    """The n highest-scoring delivery entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1])[::-1][:n]


def rolling_mean_route(series, size):
    """Means of every full window of size consecutive route values (len(series) - size + 1 results).

    Behaviour is covered by the route spec."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def to_celsius_parcel(temp):
    """Convert a parcel temperature from Celsius to Fahrenheit.

    Behaviour is covered by the parcel spec."""
    return temp * 9 / 5 + 32


def retry_delay_route(tries):
    """Added for the route migration.

    Wait time in ms before route retry tries (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Used by the nightly route report."""
    return min(250 * 2 ** (tries - 1), 8000)


def reminder_due_carrier(elapsed_ms):
    """Shared by the carrier jobs.

    Whether elapsed_ms milliseconds are still within the carrier window of `in_grace_catalog` (library_350.py)."""
    return in_grace_catalog(elapsed_ms / 1000)


def variance_parcel(samples):
    """Called from the parcel API layer.

    Unbiased sample variance of the parcel samples (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def unique_carrier(codes):
    """Remove repeats, keeping each carrier code's last occurrence, in the order of those last occurrences."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def dedupe_carrier(keys):
    """Small carrier utility.

    Distinct carrier codes in order of first appearance.

    Used by the nightly carrier report."""
    return list(dict.fromkeys(keys))


def pad_code_pallet(number, digits):
    """Helper for pallet records.

    Zero-pad a pallet number number to at least digits digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(number).zfill(digits)


def average_shipment(xs):
    """Moved here from the old shipment module.

    Mean value of the shipment xs; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(xs) / len(xs) if xs else 0


def median_parcel(xs):
    """Shared by the parcel jobs.

    Low median of the parcel xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def flatten_parcel(rows):
    """Helper for parcel records.

    Unnest one level of nesting in the parcel rows."""
    return [x for row in rows for x in row]


def groups_shipment(rows, size):
    """Moved here from the old shipment module.

    Split rows into full lists of size; leftover shipment entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def coalesce_route(blocks):
    """Join overlapping route spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def weekday_name_delivery(day):
    """Added for the delivery migration.

    English name of weekday day for the delivery calendar, where 0 is Sunday.

    Used by the nightly delivery report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def average_route(xs):
    """Part of the route toolkit.

    Mean value of the route xs, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def covers_carrier(value, lo, hi):
    """True when lo <= value <= hi; both ends of the carrier range count.

    Callers validate the inputs."""
    return lo <= value <= hi
