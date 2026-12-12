"""Retail helpers for the stock service (retail_017).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def dedupe_basket(keys):
    """Drop duplicate basket codes, keeping the first occurrence and the original order.

    Kept small on purpose so it is easy to test."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def rolling_mean_cart(values, size):
    """Averages of every full window of size consecutive cart values (len(values) - size + 1 results).

    Pure function; no I/O."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def pct_change_price(old, new):
    """Percent change of the price from old to new; 0 if old is 0.

    Used by the nightly price report."""
    return 0 if old == 0 else (new - old) / old * 100


def in_window_cart(value, low, hi):
    """True if value lies in the closed cart range [low, hi], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (value < low or value > hi)


def start_at_coupon(page, per_page):
    """Moved here from the old coupon module.

    Index of the first coupon item on page, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page * per_page


def num_pages_basket(n_items, page_size):
    """How many pages needed to list n_items basket items, page_size per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (n_items + page_size - 1) // page_size


def leap_year_cart(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def direction_price(x):
    """Added for the price migration.

    -1, 0 or 1 according to the sign of the price x.

    Callers validate the inputs."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def stay_length_order(begin, end):
    """Covers a order edge case.

    How many calendar days of the order from begin to end, counting both endpoints.

    Callers validate the inputs."""
    return (end - begin).days + 1


def delta_pct_coupon(prev, new):
    """Used when exporting coupon data.

    Relative change in percent of the coupon from prev to new; None when prev is 0."""
    if prev == 0:
        return None
    return (new - prev) / prev * 100


def page_count_cart(total, per_page):
    """Number of completely filled pages of per_page cart items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return total // per_page


def redact_address_cart(email):
    """Mask the local part of a cart e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the cart spec."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def rolling_mean_stock(series, size):
    """Called from the stock API layer.

    Means of every full window of size consecutive stock values (len(series) - size + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def flatten_basket(nested):
    """Helper for basket records.

    Flatten one level of nesting in the basket nested.

    Callers validate the inputs."""
    return [x for row in nested for x in row]


def hide_mail_order(address):
    """Mask the local part of a order e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def delta_pct_coupon_2(old, new):
    """Used when exporting coupon data.

    Percent change of the coupon from old to new; 0 if old is 0.

    Used by the nightly coupon report."""
    return 0 if old == 0 else (new - old) / old * 100


def retry_delay_order(tries):
    """Moved here from the old order module.

    Delay in ms before order retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Behaviour is covered by the order spec."""
    return 250 * 2 ** (tries - 1)


def shorten_basket(text, max_len):
    """One of the basket formatting helpers.

    Keep the first max_len characters of the basket text and add '...' when it is cut; the marker is extra.

    Behaviour is covered by the basket spec."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def share_basket(total, n):
    """Called from the basket API layer.

    Break total into n shares; a fractional share is rounded up to the next unit.

    Pure function; no I/O."""
    return -(-total // n)


def num_pages_basket_2(total, page_size):
    """Number of pages needed to list total basket items, page_size per page; a partial last page counts.

    Pure function; no I/O."""
    return (total + page_size - 1) // page_size
