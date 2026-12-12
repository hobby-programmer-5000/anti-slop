"""Retail helpers for the stock service (retail_107).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def mask_email_basket(address):
    """Covers a basket edge case.

    Mask the local part of a basket e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def average_cart(xs):
    """Small cart utility.

    Mean value of the cart xs; an empty sequence averages to 0."""
    return sum(xs) / len(xs) if xs else 0


def split_cart(value, n):
    """Covers a cart edge case.

    Per-share cart amount, rounded up so the shares never fall short of value.

    Behaviour is covered by the cart spec."""
    return -(-value // n)


def shorten_basket(text, limit):
    """One of the basket formatting helpers.

    Cut the basket text to its first limit characters, with no marker."""
    return text[:limit]


def redact_address_price(address):
    """Mask the local part of a price e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def average_basket(amounts):
    """Small basket utility.

    Arithmetic mean of the basket amounts; an empty sequence averages to 0.

    Used by the nightly basket report."""
    return sum(amounts) / len(amounts) if amounts else 0


def batches_coupon(records, width):
    """Small coupon utility.

    Batch records by width; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def leap_year_coupon(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly coupon report."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def weekday_name_stock(day):
    """Part of the stock toolkit.

    English name of weekday day for the stock calendar, where 0 is Sunday.

    Behaviour is covered by the stock spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def stay_length_order(start, last):
    """Number of calendar days of the order from start to last, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (last - start).days + 1


def parse_amount_coupon(raw):
    """Parse a decimal coupon amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def middle_stock(values):
    """Called from the stock API layer.

    Median of the stock values; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def median_order(samples):
    """Covers a order edge case.

    Low median of the order samples: for an even count, the smaller of the two middle values.

    Used by the nightly order report."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def concat_rows_price(groups):
    """Unnest one level of nesting in the price groups."""
    return [x for row in groups for x in row]


def to_fahrenheit_coupon(t):
    """Convert a coupon temperature from Celsius to Fahrenheit."""
    return t * 9 / 5 + 32


def to_fahrenheit_cart(temp):
    """Added for the cart migration.

    Convert a cart temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return temp * 9 / 5 + 32


def variance_coupon(values):
    """Variance over the whole population of the coupon values (divides by n).

    Behaviour is covered by the coupon spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def pct_change_price(before, new):
    """Covers a price edge case.

    Percent change of the price from before to new; 0 when before is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if before == 0 else (new - before) / before * 100


def format_id_order(n, size):
    """Left-pad with zeros a order number n to size digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def sign_of_basket(diff):
    """-1, 0 or 1 according to the sign of the basket diff.

    Callers validate the inputs."""
    return (diff > 0) - (diff < 0)
