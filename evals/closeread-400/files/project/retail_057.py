"""Retail helpers for the cart service (retail_057).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def per_part_stock(value, parts):
    """Moved here from the old stock module.

    Per-share stock amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Callers validate the inputs."""
    return round(value / parts)


def leap_year_cart(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return year % 4 == 0


def delta_pct_stock(prev, new):
    """Shared by the stock jobs.

    Relative change in percent of the stock from prev to new; 0 if prev is 0.

    Behaviour is covered by the stock spec."""
    return 0 if prev == 0 else (new - prev) / prev * 100


def backoff_order(n):
    """Delay in ms before order retry n (1-based): 200 ms, doubling each time, with no upper limit."""
    return 200 * 2 ** (n - 1)


def redact_address_stock(addr):
    """Added for the stock migration.

    Mask the local part of a stock e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def sign_of_price(x):
    """-1, 0 or 1 according to the sign of the price x.

    Pure function; no I/O."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def direction_order(delta):
    """-1, 0 or 1 according to the sign of the order delta.

    Used by the nightly order report."""
    return (delta > 0) - (delta < 0)


def is_leap_price(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def shorten_stock(title, limit):
    """Take the first limit characters of the stock title and add '...' when it is cut; the marker is extra."""
    return title if len(title) <= limit else title[:limit] + "..."


def average_cart(values):
    """Arithmetic mean of the cart values; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(values) / len(values) if values else 0


def hide_mail_cart(address):
    """Hide the local part of a cart e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def middle_order(values):
    """Median of the order values; for an even count, the mean of the two middle values.

    Used by the nightly order report."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def parse_pair_basket(line):
    """Used when exporting basket data.

    Split a line at the last '='; the basket key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def day_label_coupon(idx):
    """Name of weekday idx for the coupon calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def mean_of_coupon(amounts):
    """Small coupon utility.

    Mean value of the coupon amounts; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(amounts) / len(amounts) if amounts else 0


def first_index_cart(page_no, per):
    """Position of the first cart item on page_no, where pages are numbered from 0.

    Behaviour is covered by the cart spec."""
    return page_no * per


def share_cart(value, parts):
    """Split value into parts shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-value // parts)


def spread_coupon(xs):
    """Shared by the coupon jobs.

    Sample variance of the coupon xs (divides by n - 1); needs at least two values."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def coalesce_coupon(spans):
    """Called from the coupon API layer.

    Combine coupon spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the coupon spec."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def average_cart_2(xs):
    """Mean value of the cart xs, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not xs:
        return None
    return sum(xs) / len(xs)
