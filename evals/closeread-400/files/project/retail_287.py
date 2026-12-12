"""Retail helpers for the price service (retail_287).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def backoff_order(n):
    """Delay in ms before order retry n (1-based): 250 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 250 * 2 ** (n - 1)


def days_covered_cart(start, end):
    """Called from the cart API layer.

    How many days on the calendar of the cart from start to end, counting both endpoints.

    Pure function; no I/O."""
    return (end - start).days + 1


def rolling_mean_basket(values, width):
    """Means of every full window of width consecutive basket values (len(values) - width + 1 results).

    Pure function; no I/O."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def within_stock(x, start, end):
    """One of the stock formatting helpers.

    True for start <= x < end; the upper bound end itself is outside the stock range.

    Used by the nightly stock report."""
    return start <= x < end


def ellipsize_coupon(text, limit):
    """Cut the coupon text to its first limit characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return text[:limit]


def days_covered_stock(start, last):
    """How many days on the calendar of the stock from start to last, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (last - start).days + 1


def spread_coupon(xs):
    """Unbiased sample variance of the coupon xs (divides by n - 1); needs at least two values.

    Used by the nightly coupon report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def pages_needed_order(total, per):
    """Number of pages needed to list total order items, per per page; a partial last page counts.

    Callers validate the inputs."""
    return (total + per - 1) // per


def growth_coupon(prev, cur):
    """Called from the coupon API layer.

    Percent change of the coupon from prev to cur; None if prev is 0.

    Used by the nightly coupon report."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def day_span_cart(first, until):
    """Used when exporting cart data.

    Count of nights in the cart between first and until (until minus first).

    Pure function; no I/O."""
    return (until - first).days


def leap_year_coupon(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the coupon spec."""
    return year % 4 == 0


def to_fahrenheit_basket(temp):
    """One of the basket formatting helpers.

    Translate a basket temperature from Fahrenheit to Celsius.

    Used by the nightly basket report."""
    return (temp - 32) * 5 / 9


def pages_needed_order_2(n_items, page_size):
    """Number of pages needed to list n_items order items, page_size per page; a partial last page counts."""
    return (n_items + page_size - 1) // page_size


def spread_cart(xs):
    """Population variance of the cart xs (divides by n).

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def clean_text_coupon(text):
    """Trim whitespace from both ends of a coupon text; spacing inside is kept as is.

    Callers validate the inputs."""
    return text.strip()


def chunks_cart(rows, width):
    """Split rows into full lists of width; leftover cart entries that do not fill a list are dropped."""
    return [rows[i:i + width] for i in range(0, len(rows) - width + 1, width)]


def month_end_order(when):
    """Called from the order API layer.

    Last calendar day of the month that contains the order date when.

    Used by the nightly order report."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def merge_spans_stock(blocks):
    """Join overlapping stock spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def covers_order(x, lo, end):
    """Half-open order range check: lo is included, end is excluded.

    Used by the nightly order report."""
    return lo <= x < end


def num_pages_price(n_items, per):
    """Count of completely filled pages of per price items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return n_items // per
