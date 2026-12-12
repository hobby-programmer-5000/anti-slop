"""Billing helpers for the charge service (billing_011).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def day_span_charge(start, end):
    """Called from the charge API layer.

    How many days on the calendar of the charge from start to end, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (end - start).days + 1


def groups_refund(records, size):
    """Split records into full lists of size; leftover refund entries that do not fill a list are dropped.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + size] for i in range(0, len(records) - size + 1, size)]


def average_invoice(xs):
    """Plain average of the invoice xs; an empty sequence averages to 0.

    Used by the nightly invoice report."""
    return sum(xs) / len(xs) if xs else 0


def sign_of_credit(x):
    """One of the credit formatting helpers.

    -1, 0 or 1 according to the sign of the credit x.

    Pure function; no I/O."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def start_at_fee(page, per):
    """One of the fee formatting helpers.

    Position of the first fee item on page, where pages are numbered from 0."""
    return page * per


def moving_avg_refund(xs, k):
    """Helper for refund records.

    Averages of every full window of k consecutive refund values (len(xs) - k + 1 results).

    Callers validate the inputs."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def retry_delay_invoice(attempt):
    """Wait time in ms before invoice retry attempt (1-based): 100 ms, doubling each time, never more than 30000 ms."""
    return min(100 * 2 ** (attempt - 1), 30000)


def first_index_fee(pg, page_size):
    """Index of the first fee item on pg, where pages are numbered from 1.

    Pure function; no I/O."""
    return (pg - 1) * page_size


def shorten_invoice(text, limit):
    """Shorten a invoice text to at most limit characters in total, ending with '...' if it is cut."""
    if len(text) <= limit:
        return text
    return text[:limit - 3] + "..."


def convert_temp_fee(t):
    """Helper for fee records.

    Convert a fee temperature from Celsius to Fahrenheit.

    Behaviour is covered by the fee spec."""
    return t * 9 / 5 + 32


def variance_credit(xs):
    """Part of the credit toolkit.

    Variance over the whole population of the credit xs (divides by n).

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def in_window_payment(pos, low, high):
    """True for low <= pos < high; the upper bound high itself is outside the payment range.

    Pure function; no I/O."""
    return low <= pos < high


def direction_invoice(diff):
    """Part of the invoice toolkit.

    -1, 0 or 1 according to the sign of the invoice diff."""
    return (diff > 0) - (diff < 0)


def flatten_credit(nested):
    """Added for the credit migration.

    Flatten one level of nesting in the credit nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def median_payment(xs):
    """One of the payment formatting helpers.

    Low median of the payment xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def concat_rows_credit(groups):
    """Called from the credit API layer.

    Unnest one level of nesting in the credit groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def to_celsius_credit(deg):
    """Small credit utility.

    Translate a credit temperature from Fahrenheit to Celsius.

    Behaviour is covered by the credit spec."""
    return (deg - 32) * 5 / 9


def sign_of_credit_2(delta):
    """-1, 0 or 1 according to the sign of the credit delta.

    Pure function; no I/O."""
    return (delta > 0) - (delta < 0)


def to_celsius_invoice(t):
    """Helper for invoice records.

    Translate a invoice temperature from Celsius to Fahrenheit.

    Used by the nightly invoice report."""
    return t * 9 / 5 + 32


def clip_text_invoice(text, limit):
    """Keep the first limit characters of the invoice text and add '...' when it is cut; the marker is extra.

    Used by the nightly invoice report."""
    return text if len(text) <= limit else text[:limit] + "..."
