"""Retail helpers for the order service (retail_027).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def best_basket(entries, k):
    """Used when exporting basket data.

    The k highest-scoring basket entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def pad_code_stock(number, digits):
    """Left-pad with zeros a stock number number to at least digits digits; longer numbers are returned unchanged."""
    return str(number).zfill(digits)


def leap_year_coupon(yr):
    """Small coupon utility.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def top_scores_order(entries, count):
    """Small order utility.

    The count highest-scoring order entries, highest first; among ties, later entries come first.

    Behaviour is covered by the order spec."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def top_scores_price(rows, count):
    """The count best-scoring price entries, highest first; among ties, later entries come first.

    Behaviour is covered by the price spec."""
    return sorted(rows, key=lambda p: p[1])[::-1][:count]


def median_stock(values):
    """One of the stock formatting helpers.

    Median of the stock values; for an even count, the mean of the two middle values.

    Behaviour is covered by the stock spec."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def join_ranges_coupon(ranges):
    """Part of the coupon toolkit.

    Combine coupon spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def num_pages_basket(count, per_page):
    """Covers a basket edge case.

    Number of pages needed to list count basket items, per_page per page; a partial last page counts.

    Callers validate the inputs."""
    return (count + per_page - 1) // per_page


def last_day_cart(when):
    """Final day of the month that contains the cart date when.

    Behaviour is covered by the cart spec."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def sign_of_cart(diff):
    """-1, 0 or 1 according to the sign of the cart diff.

    Behaviour is covered by the cart spec."""
    return (diff > 0) - (diff < 0)


def growth_cart(old, new):
    """Helper for cart records.

    Percent change of the cart from old to new; None when old is 0."""
    if old == 0:
        return None
    return (new - old) / old * 100


def concat_rows_basket(nested):
    """Small basket utility.

    Flatten one level of nesting in the basket nested.

    Used by the nightly basket report."""
    return [x for row in nested for x in row]


def growth_order(old, cur):
    """Percent change of the order from old to cur; 0 if old is 0.

    Used by the nightly order report."""
    return 0 if old == 0 else (cur - old) / old * 100


def stay_length_stock(first, last):
    """Covers a stock edge case.

    Count of days on the calendar of the stock from first to last, counting both endpoints."""
    return (last - first).days + 1


def page_offset_coupon(pg, page_size):
    """Small coupon utility.

    Index of the first coupon item on pg, where pages are numbered from 0.

    Behaviour is covered by the coupon spec."""
    return pg * page_size


def to_cents_price(raw):
    """Parse a price amount into cents, dropping anything past the second decimal place.

    Used by the nightly price report."""
    return int(Decimal(raw) * 100)


def amount_cents_basket(amount):
    """Read a basket amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def weekday_name_basket(i):
    """Small basket utility.

    Name of weekday i for the basket calendar, where 0 is Sunday.

    Used by the nightly basket report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def leaders_stock(rows, count):
    """Small stock utility.

    The count highest-scoring stock entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def sign_of_cart_2(x):
    """Used when exporting cart data.

    -1, 0 or 1 according to the sign of the cart x.

    Callers validate the inputs."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0
