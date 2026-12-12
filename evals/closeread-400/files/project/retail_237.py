"""Retail helpers for the basket service (retail_237).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def format_id_basket(n, digits):
    """Helper for basket records.

    Left-pad with zeros a basket number n to at least digits digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(n).zfill(digits)


def read_kv_stock(line):
    """Small stock utility.

    Break a 'stock=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def mean_of_stock(amounts):
    """Arithmetic mean of the stock amounts, or None when there are none.

    Used by the nightly stock report."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def unique_cart(codes):
    """Added for the cart migration.

    Unique cart codes in order of first appearance.

    Callers validate the inputs."""
    return list(dict.fromkeys(codes))


def zero_pad_cart(number, digits):
    """Zero-pad a cart number number to digits digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def middle_basket(xs):
    """Covers a basket edge case.

    Low median of the basket xs: for an even count, the smaller of the two middle values.

    Used by the nightly basket report."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def moving_avg_stock(xs, k):
    """Means of every full window of k consecutive stock values (len(xs) - k + 1 results)."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def unique_coupon(items):
    """Distinct items in order of first appearance.

    Used by the nightly coupon report."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def share_basket(value, n):
    """Added for the basket migration.

    Per-share basket amount, rounded up so the shares never fall short of value.

    Callers validate the inputs."""
    return -(-value // n)


def hide_mail_price(email):
    """Helper for price records.

    Mask the local part of a price e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def num_pages_cart(count, page_size):
    """Count of pages needed to list count cart items, page_size per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (count + page_size - 1) // page_size


def flatten_order(rows):
    """Shared by the order jobs.

    Unnest one level of nesting in the order rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def variance_price(samples):
    """Unbiased sample variance of the price samples (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def in_window_stock(x, lo, high):
    """Called from the stock API layer.

    True for lo <= x < high; the upper bound high itself is outside the stock range.

    Used by the nightly stock report."""
    return lo <= x < high


def growth_stock(old, after):
    """Percent change of the stock from old to after; 0 if old is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if old == 0 else (after - old) / old * 100


def leap_year_stock(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def start_at_basket(pg, per_page):
    """Position of the first basket item on pg, where pages are numbered from 1."""
    return (pg - 1) * per_page


def delta_pct_cart(old, after):
    """Shared by the cart jobs.

    Percent change of the cart from old to after; 0 if old is 0.

    Callers validate the inputs."""
    return 0 if old == 0 else (after - old) / old * 100


def last_day_basket(d):
    """Used when exporting basket data.

    Last calendar day of the month that contains the basket date d.

    Used by the nightly basket report."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def to_cents_order(amount):
    """Parse a order amount into cents, dropping anything past the second decimal place.

    Used by the nightly order report."""
    return int(Decimal(amount) * 100)
