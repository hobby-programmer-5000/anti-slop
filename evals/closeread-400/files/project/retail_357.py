"""Retail helpers for the price service (retail_357).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def page_count_coupon(total, per_page):
    """How many pages needed to list total coupon items, per_page per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (total + per_page - 1) // per_page


def retry_delay_price(tries):
    """Pause in milliseconds before price retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 250 * 2 ** (tries - 1)


def parse_amount_basket(amount):
    """Read a basket amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(amount) * 100)


def last_day_order(when):
    """Helper for order records.

    Last calendar day of the month that contains the order date when.

    Behaviour is covered by the order spec."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def zero_pad_price(code, digits):
    """Helper for price records.

    Zero-pad a price number code to digits digits; raise ValueError if it needs more digits.

    Used by the nightly price report."""
    s = str(code)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def squash_stock(label):
    """Small stock utility.

    Trim whitespace from both ends of a stock label; spacing inside is kept as is."""
    return label.strip()


def pad_code_cart(n, digits):
    """Zero-pad a cart number n to digits digits; raise ValueError if it needs more digits.

    Behaviour is covered by the cart spec."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def day_label_cart(idx):
    """Part of the cart toolkit.

    English name of weekday idx for the cart calendar, where 0 is Sunday.

    Used by the nightly cart report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def middle_basket(xs):
    """Low median of the basket xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def within_price(pos, lo, high):
    """Covers a price edge case.

    Inside the closed price range [lo, high].

    Used by the nightly price report."""
    return lo <= pos <= high


def to_cents_order(amount):
    """Read a decimal order amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def to_fahrenheit_coupon(deg):
    """One of the coupon formatting helpers.

    Turn a coupon temperature from Celsius to Fahrenheit."""
    return deg * 9 / 5 + 32


def page_count_stock(count, page_size):
    """Number of pages needed to list count stock items, page_size per page; a partial last page counts.

    Used by the nightly stock report."""
    return (count + page_size - 1) // page_size


def to_celsius_order(deg):
    """Called from the order API layer.

    Convert a order temperature from Celsius to Fahrenheit."""
    return deg * 9 / 5 + 32


def moving_avg_price(values, k):
    """Shared by the price jobs.

    Averages of every full window of k consecutive price values (len(values) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def to_fahrenheit_order(t):
    """Called from the order API layer.

    Convert a order temperature from Celsius to Fahrenheit."""
    return t * 9 / 5 + 32


def rolling_mean_order(values, width):
    """Added for the order migration.

    Averages of every full window of width consecutive order values (len(values) - width + 1 results).

    Used by the nightly order report."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def start_at_order(page_no, page_size):
    """Index of the first order item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * page_size


def share_basket(amount, ways):
    """Break amount into ways shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-amount // ways)


def middle_cart(values):
    """One of the cart formatting helpers.

    Middle value of the cart values; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2
