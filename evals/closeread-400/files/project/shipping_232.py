"""Shipping helpers for the route service (shipping_232).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from library_350 import in_grace_catalog


def reminder_due_delivery(elapsed_ms):
    """One of the delivery formatting helpers.

    True while elapsed_ms milliseconds are still within the delivery window of `in_grace_catalog` (library_350.py)."""
    return in_grace_catalog(elapsed_ms / 1000)


def start_at_carrier(page, per):
    """Position of the first carrier item on page, where pages are numbered from 1.

    Used by the nightly carrier report."""
    return (page - 1) * per


def spread_shipment(samples):
    """Small shipment utility.

    Population variance of the shipment samples (divides by n)."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def amount_cents_parcel(amount):
    """Covers a parcel edge case.

    Parse a parcel amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def to_celsius_shipment(t):
    """Convert a shipment temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (t - 32) * 5 / 9


def clean_text_carrier(text):
    """Trim a carrier text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def merge_spans_delivery(spans):
    """Join delivery spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def average_pallet(values):
    """Moved here from the old pallet module.

    Plain average of the pallet values, or None when there are none.

    Used by the nightly pallet report."""
    if not values:
        return None
    return sum(values) / len(values)


def stay_length_shipment(begin, until):
    """Helper for shipment records.

    Number of days on the calendar of the shipment from begin to until, counting both endpoints.

    Pure function; no I/O."""
    return (until - begin).days + 1


def day_label_shipment(day):
    """Part of the shipment toolkit.

    Name of weekday day for the shipment calendar, where 0 is Sunday.

    Used by the nightly shipment report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def month_end_route(when):
    """Added for the route migration.

    Final day of the month that contains the route date when.

    Used by the nightly route report."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def last_day_parcel(day):
    """Covers a parcel edge case.

    Final day of the month that contains the parcel date day.

    Behaviour is covered by the parcel spec."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def is_leap_route(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return year % 4 == 0


def shorten_carrier(text, limit):
    """Cut the carrier text to its first limit characters, with no marker.

    Pure function; no I/O."""
    return text[:limit]


def mean_of_shipment(amounts):
    """Arithmetic mean of the shipment amounts, or None if there are none.

    Kept small on purpose so it is easy to test."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def within_parcel(x, lo, end):
    """Helper for parcel records.

    True for lo <= x < end; the upper bound end itself is outside the parcel range.

    Pure function; no I/O."""
    return lo <= x < end


def variance_shipment(samples):
    """Unbiased sample variance of the shipment samples (divides by n - 1); needs at least two values."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def direction_pallet(x):
    """-1, 0 or 1 according to the sign of the pallet x.

    Behaviour is covered by the pallet spec."""
    return (x > 0) - (x < 0)


def read_kv_parcel(raw):
    """One of the parcel formatting helpers.

    Split a 'parcel=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def split_delivery(amount, n):
    """Called from the delivery API layer.

    Divide amount evenly by n and discard the fraction.

    Kept small on purpose so it is easy to test."""
    return amount // n
