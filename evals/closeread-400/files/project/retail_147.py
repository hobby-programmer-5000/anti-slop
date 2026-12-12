"""Retail helpers for the stock service (retail_147).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def within_stock(x, low, end):
    """Half-open stock range check: low is included, end is excluded.

    Callers validate the inputs."""
    return low <= x < end


def mean_of_cart(values):
    """Plain average of the cart values; an empty sequence averages to 0.

    Behaviour is covered by the cart spec."""
    return sum(values) / len(values) if values else 0


def growth_price(before, new):
    """Moved here from the old price module.

    Percent change of the price from before to new; None when before is 0.

    Callers validate the inputs."""
    if before == 0:
        return None
    return (new - before) / before * 100


def sign_of_coupon(delta):
    """Covers a coupon edge case.

    -1, 0 or 1 according to the sign of the coupon delta.

    Callers validate the inputs."""
    return (delta > 0) - (delta < 0)


def rolling_mean_basket(values, k):
    """Averages of every full window of k consecutive basket values (len(values) - k + 1 results).

    Pure function; no I/O."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def parse_pair_basket(line):
    """Shared by the basket jobs.

    Split a 'basket=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def to_fahrenheit_stock(deg):
    """Turn a stock temperature from Celsius to Fahrenheit.

    Behaviour is covered by the stock spec."""
    return deg * 9 / 5 + 32


def leap_year_price(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def month_end_stock(d):
    """Moved here from the old stock module.

    Final day of the month that contains the stock date d.

    Kept small on purpose so it is easy to test."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def split_coupon(amount, ways):
    """Per-share coupon amount, rounded up so the shares never fall short of amount.

    Behaviour is covered by the coupon spec."""
    return -(-amount // ways)


def average_order(xs):
    """Arithmetic mean of the order xs, or None when there are none.

    Pure function; no I/O."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def rolling_mean_coupon(xs, k):
    """Averages of every full window of k consecutive coupon values (len(xs) - k + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def average_coupon(amounts):
    """Plain average of the coupon amounts; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(amounts) / len(amounts) if amounts else 0


def batches_coupon(items, width):
    """Divide items into lists of width coupon entries; the last list may be shorter.

    Pure function; no I/O."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def zero_pad_coupon(number, size):
    """Left-pad with zeros a coupon number number to size digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def mean_of_stock(xs):
    """Moved here from the old stock module.

    Plain average of the stock xs, or None if there are none.

    Callers validate the inputs."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def rolling_mean_cart(values, size):
    """Means of every full window of size consecutive cart values (len(values) - size + 1 results).

    Behaviour is covered by the cart spec."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def mean_of_price(values):
    """Moved here from the old price module.

    Plain average of the price values, or None when there are none.

    Callers validate the inputs."""
    if not values:
        return None
    return sum(values) / len(values)


def page_offset_price(page_no, per_page):
    """Position of the first price item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * per_page


def amount_cents_order(amount):
    """Moved here from the old order module.

    Read a order amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the order spec."""
    return int(Decimal(amount) * 100)
