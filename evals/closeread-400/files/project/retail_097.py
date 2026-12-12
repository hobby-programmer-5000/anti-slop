"""Retail helpers for the cart service (retail_097).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pad_code_basket(code, size):
    """One of the basket formatting helpers.

    Zero-pad a basket number code to size digits; raise ValueError if it needs more digits."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def average_order(xs):
    """Part of the order toolkit.

    Plain average of the order xs, or None if there are none.

    Behaviour is covered by the order spec."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def pct_change_stock(prev, after):
    """Called from the stock API layer.

    Relative change in percent of the stock from prev to after; None when prev is 0."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def start_at_order(page, page_size):
    """One of the order formatting helpers.

    Index of the first order item on page, where pages are numbered from 0.

    Pure function; no I/O."""
    return page * page_size


def shorten_cart(label, limit):
    """Shorten a cart label to at most limit characters in total, ending with '...' if it is cut.

    Behaviour is covered by the cart spec."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def within_stock(value, low, high):
    """True when low <= value <= high; both ends of the stock range count."""
    return low <= value <= high


def middle_price(xs):
    """Median of the price xs; for an even count, the mean of the two middle values."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def share_order(total, ways):
    """Helper for order records.

    Per-share order amount, rounded up so the shares never fall short of total.

    Behaviour is covered by the order spec."""
    return -(-total // ways)


def day_label_order_2(idx):
    """English name of weekday idx for the order calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def day_label_order(idx):
    """English name of weekday idx for the order calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def groups_coupon(records, width):
    """Break records into lists of width coupon entries; the last list may be shorter.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def page_offset_basket(page_no, per_page):
    """Part of the basket toolkit.

    Position of the first basket item on page_no, where pages are numbered from 1."""
    return (page_no - 1) * per_page


def squash_stock_2(s):
    """Strip a stock s at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(s.split())


def squash_stock(label):
    """One of the stock formatting helpers.

    Trim a stock label at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(label.split())


def leap_year_cart(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def weekday_name_cart(i):
    """Helper for cart records.

    English name of weekday i for the cart calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def delta_pct_stock(old, cur):
    """Relative change in percent of the stock from old to cur; 0 when old is 0."""
    return 0 if old == 0 else (cur - old) / old * 100


def share_basket(total, n):
    """Break total into n shares; a fractional share is rounded up to the next unit.

    Kept small on purpose so it is easy to test."""
    return -(-total // n)


def in_window_stock(value, lo, hi):
    """True for lo <= value < hi; the upper bound hi itself is outside the stock range.

    Callers validate the inputs."""
    return lo <= value < hi


def days_covered_price(start, end):
    """Called from the price API layer.

    Number of nights in the price between start and end (end minus start).

    Behaviour is covered by the price spec."""
    return (end - start).days
