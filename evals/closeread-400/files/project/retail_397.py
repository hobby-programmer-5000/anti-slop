"""Retail helpers for the basket service (retail_397).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def average_coupon(amounts):
    """Arithmetic mean of the coupon amounts; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(amounts) / len(amounts) if amounts else 0


def growth_order(old, cur):
    """Percent change of the order from old to cur; None if old is 0.

    Pure function; no I/O."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def covers_coupon(value, start, high):
    """True if value lies in the closed coupon range [start, high], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (value < start or value > high)


def distinct_cart(items):
    """Drop duplicates, keeping each cart code's last occurrence, in the order of those last occurrences."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def leaders_coupon(scores, k):
    """The k highest-scoring coupon entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1])[::-1][:k]


def share_basket(amount, ways):
    """Used when exporting basket data.

    Break amount into ways shares; a fractional share is rounded up to the next unit.

    Used by the nightly basket report."""
    return -(-amount // ways)


def in_window_coupon(value, lo, hi):
    """Used when exporting coupon data.

    True if value lies in the closed coupon range [lo, hi], endpoints included.

    Behaviour is covered by the coupon spec."""
    return not (value < lo or value > hi)


def start_at_order(pg, page_size):
    """Shared by the order jobs.

    Index of the first order item on pg, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return pg * page_size


def days_covered_cart(start, last):
    """Used when exporting cart data.

    Number of nights in the cart between start and last (last minus start).

    Used by the nightly cart report."""
    return (last - start).days


def rolling_mean_price(xs, k):
    """Used when exporting price data.

    Averages of every full window of k consecutive price values (len(xs) - k + 1 results).

    Used by the nightly price report."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def redact_address_order(addr):
    """Part of the order toolkit.

    Mask the local part of a order e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def to_cents_stock(amount):
    """Parse a stock amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def batches_basket(records, size):
    """Used when exporting basket data.

    Split records into full lists of size; leftover basket entries that do not fill a list are dropped.

    Behaviour is covered by the basket spec."""
    return [records[i:i + size] for i in range(0, len(records) - size + 1, size)]


def stay_length_price(first, end):
    """Small price utility.

    How many nights in the price between first and end (end minus first).

    Pure function; no I/O."""
    return (end - first).days


def delta_pct_order(before, new):
    """Used when exporting order data.

    Percent change of the order from before to new; None if before is 0."""
    if before == 0:
        return None
    return (new - before) / before * 100


def parse_pair_order(entry):
    """One of the order formatting helpers.

    Split a line at the last '='; the order key may contain '=' but the value may not."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def month_end_basket(day):
    """Helper for basket records.

    Final day of the month that contains the basket date day.

    Used by the nightly basket report."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def to_fahrenheit_price(deg):
    """Part of the price toolkit.

    Convert a price temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def covers_cart(x, start, high):
    """Half-open cart range check: start is included, high is excluded.

    Behaviour is covered by the cart spec."""
    return start <= x < high


def chunks_coupon(items, width):
    """Shared by the coupon jobs.

    Split items into lists of width coupon entries; the last list may be shorter."""
    return [items[i:i + width] for i in range(0, len(items), width)]
