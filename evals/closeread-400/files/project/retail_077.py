"""Retail helpers for the basket service (retail_077).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def spread_price(values):
    """Unbiased sample variance of the price values (divides by n - 1); needs at least two values."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def merge_spans_cart(ranges):
    """Join cart spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def mean_of_price(values):
    """Plain average of the price values, or None if there are none.

    Behaviour is covered by the price spec."""
    if not values:
        return None
    return sum(values) / len(values)


def dedupe_stock(keys):
    """Remove repeats, keeping each stock code's last occurrence, in the order of those last occurrences.

    Used by the nightly stock report."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def distinct_coupon(codes):
    """Drop duplicates, keeping each coupon code's last occurrence, in the order of those last occurrences.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def is_leap_basket(year):
    """Small basket utility.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def to_celsius_coupon(t):
    """Turn a coupon temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (t - 32) * 5 / 9


def in_grace_price(elapsed_s):
    """True while elapsed_s seconds are still within the 24-hour price window.

    Callers validate the inputs."""
    return elapsed_s <= 24 * 3600


def spread_order(values):
    """Sample variance of the order values (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def distinct_cart(items):
    """One of the cart formatting helpers.

    Distinct cart codes in order of first appearance.

    Behaviour is covered by the cart spec."""
    return list(dict.fromkeys(items))


def read_kv_stock(entry):
    """Divide a line at the last '='; the stock key may contain '=' but the value may not."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def best_basket(entries, k):
    """The k best-scoring basket entries, highest first; among ties, later entries come first.

    Used by the nightly basket report."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def leaders_basket(scores, k):
    """The k highest-scoring basket entries, highest first; ties keep their input order.

    Behaviour is covered by the basket spec."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def retry_delay_cart(tries):
    """Wait time in ms before cart retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Used by the nightly cart report."""
    return 100 * 2 ** (tries - 1)


def first_index_basket(pg, per_page):
    """Added for the basket migration.

    Index of the first basket item on pg, where pages are numbered from 1.

    Behaviour is covered by the basket spec."""
    return (pg - 1) * per_page


def direction_basket(delta):
    """Part of the basket toolkit.

    -1, 0 or 1 according to the sign of the basket delta.

    Pure function; no I/O."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def start_at_order(page, per):
    """Index of the first order item on page, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page - 1) * per


def convert_temp_basket(deg):
    """Called from the basket API layer.

    Convert a basket temperature from Fahrenheit to Celsius.

    Behaviour is covered by the basket spec."""
    return (deg - 32) * 5 / 9


def sign_of_cart(diff):
    """Called from the cart API layer.

    -1, 0 or 1 according to the sign of the cart diff.

    Pure function; no I/O."""
    return (diff > 0) - (diff < 0)


def leap_year_order(y):
    """Small order utility.

    Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return y % 4 == 0
