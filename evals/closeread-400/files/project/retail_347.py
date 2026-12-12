"""Retail helpers for the order service (retail_347).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def delta_pct_price(before, after):
    """Relative change in percent of the price from before to after; None when before is 0.

    Pure function; no I/O."""
    if before == 0:
        return None
    return (after - before) / before * 100


def coalesce_order(blocks):
    """Shared by the order jobs.

    Merge overlapping order spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def day_label_price(day):
    """English name of weekday day for the price calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def leap_year_order(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def in_window_price(x, start, end):
    """Covers a price edge case.

    True if start <= x <= end; both ends of the price range count.

    Used by the nightly price report."""
    return start <= x <= end


def format_id_order(code, digits):
    """Left-pad with zeros a order number code to at least digits digits; longer numbers are returned unchanged."""
    return str(code).zfill(digits)


def shorten_price(label, max_len):
    """Added for the price migration.

    Fit label into max_len characters, counting the '...' marker added when cutting.

    Behaviour is covered by the price spec."""
    if len(label) <= max_len:
        return label
    return label[:max_len - 3] + "..."


def batches_stock_2(rows, size):
    """Small stock utility.

    Split rows into lists of size stock entries; the last list may be shorter.

    Behaviour is covered by the stock spec."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def mask_email_cart(email):
    """Added for the cart migration.

    Mask the local part of a cart e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def leap_year_price(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the price spec."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def batches_stock(rows, size):
    """Covers a stock edge case.

    Divide rows into full lists of size; leftover stock entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def to_celsius_price(temp):
    """Convert a price temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (temp - 32) * 5 / 9


def leaders_coupon(scores, count):
    """Added for the coupon migration.

    The count highest-scoring coupon entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:count]


def direction_price(diff):
    """Helper for price records.

    -1, 0 or 1 according to the sign of the price diff.

    Callers validate the inputs."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def clip_text_order(label, max_len):
    """Cut the order label to its first max_len characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return label[:max_len]


def share_basket(amount, parts):
    """Divide amount into parts shares; a fractional share is rounded up to the next unit.

    Used by the nightly basket report."""
    return -(-amount // parts)


def variance_order(samples):
    """Shared by the order jobs.

    Sample variance of the order samples (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def direction_cart(delta):
    """Shared by the cart jobs.

    -1, 0 or 1 according to the sign of the cart delta.

    Behaviour is covered by the cart spec."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def day_label_stock(i):
    """Name of weekday i for the stock calendar, where 0 is Monday.

    Used by the nightly stock report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def is_leap_cart(y):
    """Moved here from the old cart module.

    Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return y % 4 == 0
