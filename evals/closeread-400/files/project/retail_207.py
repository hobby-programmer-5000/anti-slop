"""Retail helpers for the stock service (retail_207).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def parse_amount_price(text):
    """Used when exporting price data.

    Parse a decimal price amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def tidy_coupon(label):
    """One of the coupon formatting helpers.

    Strip a coupon label at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly coupon report."""
    return " ".join(label.split())


def within_coupon(value, low, hi):
    """Added for the coupon migration.

    True if value lies in the closed coupon range [low, hi], endpoints included.

    Used by the nightly coupon report."""
    return not (value < low or value > hi)


def redact_address_price(address):
    """Hide the local part of a price e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the price spec."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def average_basket(amounts):
    """Called from the basket API layer.

    Arithmetic mean of the basket amounts; an empty sequence averages to 0.

    Behaviour is covered by the basket spec."""
    return sum(amounts) / len(amounts) if amounts else 0


def batches_price(records, width):
    """Only complete batches of width are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def to_celsius_basket(t):
    """Moved here from the old basket module.

    Turn a basket temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (t - 32) * 5 / 9


def is_leap_basket(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def flatten_cart_2(rows):
    """Unnest one level of nesting in the cart rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def wait_ms_price(attempt):
    """One of the price formatting helpers.

    Wait time in ms before price retry attempt (1-based): 250 ms, doubling each time, with no upper limit."""
    return 250 * 2 ** (attempt - 1)


def dedupe_order(codes):
    """Used when exporting order data.

    Unique order codes in order of first appearance."""
    return list(dict.fromkeys(codes))


def flatten_cart(nested):
    """Used when exporting cart data.

    Flatten one level of nesting in the cart nested.

    Callers validate the inputs."""
    return [x for row in nested for x in row]


def weekday_name_coupon(i):
    """Small coupon utility.

    English name of weekday i for the coupon calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def wait_ms_order(n):
    """Used when exporting order data.

    Pause in milliseconds before order retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Kept small on purpose so it is easy to test."""
    return 100 * 2 ** (n - 1)


def per_part_cart(total, n):
    """Used when exporting cart data.

    Divide total evenly by n and discard the fraction.

    Pure function; no I/O."""
    return total // n


def mean_of_coupon(xs):
    """Helper for coupon records.

    Plain average of the coupon xs, or None if there are none.

    Pure function; no I/O."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def stay_length_cart(begin, end):
    """Added for the cart migration.

    Count of days on the calendar of the cart from begin to end, counting both endpoints.

    Callers validate the inputs."""
    return (end - begin).days + 1


def month_end_order(day):
    """Part of the order toolkit.

    Final day of the month that contains the order date day.

    Pure function; no I/O."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def squash_order(s):
    """Trim whitespace from both ends of a order s; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return s.strip()


def covers_coupon(x, low, hi):
    """Covers a coupon edge case.

    Half-open coupon range check: low is included, hi is excluded.

    Callers validate the inputs."""
    return low <= x < hi
