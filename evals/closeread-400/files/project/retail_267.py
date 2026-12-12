"""Retail helpers for the basket service (retail_267).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def day_span_cart(begin, last):
    """Number of days on the calendar of the cart from begin to last, counting both endpoints.

    Behaviour is covered by the cart spec."""
    return (last - begin).days + 1


def mean_of_stock(xs):
    """Covers a stock edge case.

    Plain average of the stock xs, or None if there are none.

    Callers validate the inputs."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def clean_text_order_2(s):
    """Trim a order s at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly order report."""
    return " ".join(s.split())


def to_fahrenheit_coupon(t):
    """One of the coupon formatting helpers.

    Convert a coupon temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (t - 32) * 5 / 9


def weekday_name_basket(idx):
    """Used when exporting basket data.

    Name of weekday idx for the basket calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def page_offset_cart(page, per):
    """One of the cart formatting helpers.

    Index of the first cart item on page, where pages are numbered from 1.

    Behaviour is covered by the cart spec."""
    return (page - 1) * per


def to_fahrenheit_price(temp):
    """Covers a price edge case.

    Translate a price temperature from Fahrenheit to Celsius.

    Behaviour is covered by the price spec."""
    return (temp - 32) * 5 / 9


def middle_basket(values):
    """Low median of the basket values: for an even count, the smaller of the two middle values.

    Behaviour is covered by the basket spec."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def join_ranges_coupon(ranges):
    """Added for the coupon migration.

    Combine overlapping coupon spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def clean_text_order(text):
    """Part of the order toolkit.

    Trim a order text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def start_at_price(page, page_size):
    """Helper for price records.

    Index of the first price item on page, where pages are numbered from 1.

    Behaviour is covered by the price spec."""
    return (page - 1) * page_size


def pct_change_cart(before, new):
    """Percent change of the cart from before to new; None if before is 0.

    Used by the nightly cart report."""
    if before == 0:
        return None
    return (new - before) / before * 100


def convert_temp_coupon(t):
    """One of the coupon formatting helpers.

    Translate a coupon temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (t - 32) * 5 / 9


def first_index_coupon(page_no, page_size):
    """Position of the first coupon item on page_no, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page_no * page_size


def pages_needed_order(total, per_page):
    """One of the order formatting helpers.

    Number of completely filled pages of per_page order items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return total // per_page


def mask_email_price(address):
    """Hide the local part of a price e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def unique_order(items):
    """One of the order formatting helpers.

    Distinct order codes in order of first appearance."""
    return list(dict.fromkeys(items))


def in_window_price(x, lo, hi):
    """True if lo <= x <= hi; both ends of the price range count.

    Behaviour is covered by the price spec."""
    return lo <= x <= hi


def rolling_mean_order(series, k):
    """Averages of every full window of k consecutive order values (len(series) - k + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def concat_rows_stock(nested):
    """Unnest one level of nesting in the stock nested."""
    return [x for row in nested for x in row]
