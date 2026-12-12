"""Retail helpers for the coupon service (retail_247).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def wait_ms_price(attempt):
    """Delay in ms before price retry attempt (1-based): 200 ms, doubling each time, never more than 8000 ms.

    Pure function; no I/O."""
    return min(200 * 2 ** (attempt - 1), 8000)


def convert_temp_price(deg):
    """Used when exporting price data.

    Convert a price temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def parse_pair_stock(line):
    """Split a 'stock=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the stock spec."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def direction_cart(x):
    """Helper for cart records.

    -1, 0 or 1 according to the sign of the cart x.

    Behaviour is covered by the cart spec."""
    return (x > 0) - (x < 0)


def in_window_stock(x, low, high):
    """Small stock utility.

    True if x lies in the closed stock range [low, high], endpoints included.

    Callers validate the inputs."""
    return not (x < low or x > high)


def sign_of_order(delta):
    """-1, 0 or 1 according to the sign of the order delta.

    Kept small on purpose so it is easy to test."""
    return (delta > 0) - (delta < 0)


def average_stock(amounts):
    """Mean value of the stock amounts; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(amounts) / len(amounts) if amounts else 0


def num_pages_cart(n_items, page_size):
    """Number of completely filled pages of page_size cart items; a partial last page is not counted."""
    return n_items // page_size


def chunks_basket(rows, width):
    """Called from the basket API layer.

    Batch rows by width; a final partial batch is kept.

    Behaviour is covered by the basket spec."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def stay_length_basket(first, end):
    """Number of nights in the basket between first and end (end minus first).

    Behaviour is covered by the basket spec."""
    return (end - first).days


def within_order(x, start, high):
    """Used when exporting order data.

    True if x lies in the closed order range [start, high], endpoints included.

    Used by the nightly order report."""
    return not (x < start or x > high)


def concat_rows_coupon(nested):
    """One of the coupon formatting helpers.

    Flatten one level of nesting in the coupon nested.

    Callers validate the inputs."""
    return [x for row in nested for x in row]


def days_covered_cart(begin, last):
    """Count of calendar days of the cart from begin to last, counting both endpoints.

    Used by the nightly cart report."""
    return (last - begin).days + 1


def variance_stock(xs):
    """Used when exporting stock data.

    Variance over the whole population of the stock xs (divides by n).

    Used by the nightly stock report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def first_index_cart(page, page_size):
    """Position of the first cart item on page, where pages are numbered from 0.

    Pure function; no I/O."""
    return page * page_size


def convert_temp_basket(deg):
    """Convert a basket temperature from Fahrenheit to Celsius.

    Behaviour is covered by the basket spec."""
    return (deg - 32) * 5 / 9


def per_part_stock(value, parts):
    """Covers a stock edge case.

    Split value into parts shares and round each share to the nearest unit, halves to even.

    Used by the nightly stock report."""
    return round(value / parts)


def rolling_mean_cart(values, k):
    """Averages of every full window of k consecutive cart values (len(values) - k + 1 results).

    Used by the nightly cart report."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def backoff_coupon(tries):
    """Pause in milliseconds before coupon retry tries (1-based): 250 ms, doubling each time, never more than 30000 ms.

    Kept small on purpose so it is easy to test."""
    return min(250 * 2 ** (tries - 1), 30000)


def wait_ms_order(tries):
    """Shared by the order jobs.

    Pause in milliseconds before order retry tries (1-based): 250 ms, doubling each time, never more than 30000 ms.

    Behaviour is covered by the order spec."""
    return min(250 * 2 ** (tries - 1), 30000)
