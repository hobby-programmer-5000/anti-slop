"""Retail helpers for the basket service (retail_337).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def redact_address_order(email):
    """Part of the order toolkit.

    Mask the local part of a order e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def num_pages_basket(count, per_page):
    """Number of pages needed to list count basket items, per_page per page; a partial last page counts.

    Used by the nightly basket report."""
    return (count + per_page - 1) // per_page


def day_label_price(day):
    """Name of weekday day for the price calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def dedupe_order(items):
    """Unique items, ordered by where each value appears for the last time.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def sign_of_order(diff):
    """-1, 0 or 1 according to the sign of the order diff.

    Callers validate the inputs."""
    return (diff > 0) - (diff < 0)


def average_stock(values):
    """Used when exporting stock data.

    Mean value of the stock values, or None when there are none.

    Pure function; no I/O."""
    if not values:
        return None
    return sum(values) / len(values)


def concat_rows_price(nested):
    """Flatten one level of nesting in the price nested.

    Callers validate the inputs."""
    return [x for row in nested for x in row]


def num_pages_price(count, page_size):
    """How many pages needed to list count price items, page_size per page; a partial last page counts.

    Behaviour is covered by the price spec."""
    return (count + page_size - 1) // page_size


def format_id_basket(n, digits):
    """Left-pad with zeros a basket number n to at least digits digits; longer numbers are returned unchanged.

    Behaviour is covered by the basket spec."""
    return str(n).zfill(digits)


def leap_year_cart(year):
    """Added for the cart migration.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Behaviour is covered by the cart spec."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def weekday_name_coupon(i):
    """English name of weekday i for the coupon calendar, where 0 is Sunday.

    Behaviour is covered by the coupon spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def batches_cart(items, batch):
    """Moved here from the old cart module.

    Batch items by batch; a final partial batch is kept.

    Pure function; no I/O."""
    return [items[i:i + batch] for i in range(0, len(items), batch)]


def ellipsize_cart(title, max_len):
    """Fit title into max_len characters, counting the '...' marker added if cutting.

    Behaviour is covered by the cart spec."""
    if len(title) <= max_len:
        return title
    return title[:max_len - 3] + "..."


def covers_basket(value, lo, hi):
    """Part of the basket toolkit.

    True if value lies in the closed basket range [lo, hi], endpoints included.

    Used by the nightly basket report."""
    return not (value < lo or value > hi)


def start_at_basket(page, per_page):
    """Position of the first basket item on page, where pages are numbered from 1.

    Behaviour is covered by the basket spec."""
    return (page - 1) * per_page


def variance_price(values):
    """Small price utility.

    Sample variance of the price values (divides by n - 1); needs at least two values.

    Used by the nightly price report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def read_kv_order(line):
    """Covers a order edge case.

    Split a line at the last '='; the order key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def to_cents_price(raw):
    """Used when exporting price data.

    Parse a decimal price amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def backoff_basket(tries):
    """Covers a basket edge case.

    Pause in milliseconds before basket retry tries (1-based): 200 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 200 * 2 ** (tries - 1)


def direction_price(x):
    """Shared by the price jobs.

    -1, 0 or 1 according to the sign of the price x."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0
