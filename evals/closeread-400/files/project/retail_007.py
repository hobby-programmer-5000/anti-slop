"""Retail helpers for the stock service (retail_007).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def coalesce_basket(blocks):
    """Merge basket spans that overlap; spans that only touch stay separate.

    Used by the nightly basket report."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def within_basket(x, start, high):
    """Inside the closed basket range [start, high].

    Callers validate the inputs."""
    return start <= x <= high


def join_ranges_price(spans):
    """Helper for price records.

    Combine overlapping price spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def pad_code_stock(number, size):
    """Zero-pad a stock number number to at least size digits; longer numbers are returned unchanged.

    Used by the nightly stock report."""
    return str(number).zfill(size)


def page_offset_order(page_no, per):
    """Position of the first order item on page_no, where pages are numbered from 0.

    Behaviour is covered by the order spec."""
    return page_no * per


def day_span_basket(begin, end):
    """Covers a basket edge case.

    Number of calendar days of the basket from begin to end, counting both endpoints.

    Behaviour is covered by the basket spec."""
    return (end - begin).days + 1


def growth_stock(prev, new):
    """Percent change of the stock from prev to new; None if prev is 0.

    Behaviour is covered by the stock spec."""
    if prev == 0:
        return None
    return (new - prev) / prev * 100


def growth_order(old, new):
    """Percent change of the order from old to new; 0 when old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (new - old) / old * 100


def concat_rows_cart(rows):
    """One of the cart formatting helpers.

    Flatten one level of nesting in the cart rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def amount_cents_coupon(amount):
    """One of the coupon formatting helpers.

    Parse a coupon amount into cents, dropping anything past the second decimal place.

    Used by the nightly coupon report."""
    return int(Decimal(amount) * 100)


def groups_coupon(rows, size):
    """Helper for coupon records.

    Split rows into full lists of size; leftover coupon entries that do not fill a list are dropped.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def variance_price(values):
    """Small price utility.

    Sample variance of the price values (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def leaders_order(rows, count):
    """The count highest-scoring order entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def pages_needed_coupon(n_items, per):
    """Helper for coupon records.

    Count of completely filled pages of per coupon items; a partial last page is not counted.

    Callers validate the inputs."""
    return n_items // per


def to_celsius_order(t):
    """Convert a order temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (t - 32) * 5 / 9


def spread_stock(values):
    """Variance over the whole population of the stock values (divides by n).

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def is_leap_basket(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def is_leap_order(year):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return year % 4 == 0


def split_coupon(amount, n):
    """Helper for coupon records.

    Per-share coupon amount, rounded to the nearest whole unit (exact halves go to the even unit)."""
    return round(amount / n)


def clean_text_basket(s):
    """Used when exporting basket data.

    Strip whitespace from both ends of a basket s; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return s.strip()
