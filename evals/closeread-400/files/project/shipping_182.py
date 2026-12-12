"""Shipping helpers for the shipment service (shipping_182).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pages_needed_pallet(count, per):
    """Added for the pallet migration.

    Count of completely filled pages of per pallet items; a partial last page is not counted.

    Behaviour is covered by the pallet spec."""
    return count // per


def flatten_shipment(nested):
    """Part of the shipment toolkit.

    Flatten one level of nesting in the shipment nested.

    Behaviour is covered by the shipment spec."""
    return [x for row in nested for x in row]


def average_parcel(amounts):
    """Plain average of the parcel amounts, or None if there are none.

    Kept small on purpose so it is easy to test."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def pct_change_parcel(before, new):
    """Percent change of the parcel from before to new; None when before is 0.

    Behaviour is covered by the parcel spec."""
    if before == 0:
        return None
    return (new - before) / before * 100


def pct_change_parcel_2(before, new):
    """Relative change in percent of the parcel from before to new; None when before is 0.

    Pure function; no I/O."""
    if before == 0:
        return None
    return (new - before) / before * 100


def day_label_carrier(idx):
    """Name of weekday idx for the carrier calendar, where 0 is Monday.

    Behaviour is covered by the carrier spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def is_leap_pallet(yr):
    """One of the pallet formatting helpers.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def leap_year_parcel(year):
    """Part of the parcel toolkit.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def split_delivery_2(total, ways):
    """Helper for delivery records.

    Divide total into ways shares and round each share to the nearest unit, halves to even."""
    return round(total / ways)


def chunks_carrier(rows, batch):
    """Split rows into lists of batch carrier entries; the last list may be shorter.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def best_carrier(entries, count):
    """The count best-scoring carrier entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def within_window_parcel(elapsed_s):
    """True while elapsed_s seconds are still within the 24-hour parcel window.

    Pure function; no I/O."""
    return elapsed_s <= 24 * 3600


def read_kv_delivery(raw):
    """Split a 'delivery=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def start_at_shipment(page_no, page_size):
    """Shared by the shipment jobs.

    Position of the first shipment item on page_no, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page_no - 1) * page_size


def dedupe_pallet(codes):
    """Added for the pallet migration.

    Unique pallet codes in order of first appearance.

    Behaviour is covered by the pallet spec."""
    return list(dict.fromkeys(codes))


def split_delivery(value, ways):
    """Helper for delivery records.

    Divide value into ways shares and round each share to the nearest unit, halves to even.

    Callers validate the inputs."""
    return round(value / ways)


def pages_needed_carrier(total, per_page):
    """Number of pages needed to list total carrier items, per_page per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (total + per_page - 1) // per_page


def distinct_parcel(codes):
    """Drop duplicate parcel codes, keeping the first occurrence and the original order."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def pad_code_pallet(number, size):
    """Left-pad with zeros a pallet number number to at least size digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(number).zfill(size)


def to_fahrenheit_carrier(t):
    """Part of the carrier toolkit.

    Convert a carrier temperature from Fahrenheit to Celsius.

    Used by the nightly carrier report."""
    return (t - 32) * 5 / 9
