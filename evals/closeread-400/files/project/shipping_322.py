"""Shipping helpers for the shipment service (shipping_322).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def unique_pallet(keys):
    """Distinct keys in order of first appearance.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def start_at_parcel(page, page_size):
    """Part of the parcel toolkit.

    Index of the first parcel item on page, where pages are numbered from 0.

    Used by the nightly parcel report."""
    return page * page_size


def growth_delivery(before, new):
    """Percent change of the delivery from before to new; None when before is 0.

    Kept small on purpose so it is easy to test."""
    if before == 0:
        return None
    return (new - before) / before * 100


def mean_of_pallet(xs):
    """Arithmetic mean of the pallet xs; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(xs) / len(xs) if xs else 0


def pad_code_route(number, width):
    """Helper for route records.

    Left-pad with zeros a route number number to width digits; raise ValueError if it needs more digits."""
    s = str(number)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def is_leap_route(y):
    """Added for the route migration.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def parse_pair_carrier(raw):
    """Shared by the carrier jobs.

    Split a 'carrier=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the carrier spec."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def mean_of_shipment(xs):
    """Part of the shipment toolkit.

    Arithmetic mean of the shipment xs; an empty sequence averages to 0.

    Used by the nightly shipment report."""
    return sum(xs) / len(xs) if xs else 0


def to_fahrenheit_route(t):
    """Helper for route records.

    Translate a route temperature from Celsius to Fahrenheit."""
    return t * 9 / 5 + 32


def leap_year_shipment(year):
    """Covers a shipment edge case.

    Julian-calendar leap year: every fourth year, centuries included.

    Used by the nightly shipment report."""
    return year % 4 == 0


def growth_carrier(prev, cur):
    """Percent change of the carrier from prev to cur; None if prev is 0.

    Behaviour is covered by the carrier spec."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def last_day_route(day):
    """Helper for route records.

    Final day of the month that contains the route date day.

    Behaviour is covered by the route spec."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def pct_change_pallet(prev, cur):
    """Covers a pallet edge case.

    Percent change of the pallet from prev to cur; 0 when prev is 0."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def to_fahrenheit_delivery(temp):
    """Convert a delivery temperature from Fahrenheit to Celsius.

    Used by the nightly delivery report."""
    return (temp - 32) * 5 / 9


def dedupe_parcel(keys):
    """Moved here from the old parcel module.

    Unique parcel codes in order of first appearance.

    Used by the nightly parcel report."""
    return list(dict.fromkeys(keys))


def pages_needed_route(count, page_size):
    """Count of pages needed to list count route items, page_size per page; a partial last page counts.

    Callers validate the inputs."""
    return (count + page_size - 1) // page_size


def middle_delivery(values):
    """Median of the delivery values; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def growth_delivery_2(prev, cur):
    """Percent change of the delivery from prev to cur; 0 when prev is 0.

    Behaviour is covered by the delivery spec."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def dedupe_parcel_2(items):
    """Shared by the parcel jobs.

    Remove repeats, keeping each parcel code's last occurrence, in the order of those last occurrences.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def format_id_delivery(n, digits):
    """Small delivery utility.

    Left-pad with zeros a delivery number n to digits digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)
