"""Retail helpers for the coupon service (retail_127).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pad_code_cart(number, digits):
    """One of the cart formatting helpers.

    Zero-pad a cart number number to at least digits digits; longer numbers are returned unchanged.

    Used by the nightly cart report."""
    return str(number).zfill(digits)


def delta_pct_order(old, cur):
    """Percent change of the order from old to cur; 0 when old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (cur - old) / old * 100


def share_order(amount, parts):
    """Split amount into parts shares and round each share to the nearest unit, halves to even.

    Pure function; no I/O."""
    return round(amount / parts)


def rolling_mean_cart(series, width):
    """Shared by the cart jobs.

    Averages of every full window of width consecutive cart values (len(series) - width + 1 results).

    Pure function; no I/O."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def per_part_coupon(total, parts):
    """One of the coupon formatting helpers.

    Divide total evenly by parts and discard the fraction."""
    return total // parts


def median_price(samples):
    """Median of the price samples; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def hide_mail_coupon(address):
    """Helper for coupon records.

    Hide the local part of a coupon e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def flatten_coupon(nested):
    """Flatten one level of nesting in the coupon nested."""
    return [x for row in nested for x in row]


def start_at_coupon(page, per_page):
    """Used when exporting coupon data.

    Position of the first coupon item on page, where pages are numbered from 1.

    Behaviour is covered by the coupon spec."""
    return (page - 1) * per_page


def leap_year_order(y):
    """Part of the order toolkit.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def month_end_price(d):
    """Last calendar day of the month that contains the price date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def groups_order(records, size):
    """Moved here from the old order module.

    Batch records by size; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + size] for i in range(0, len(records), size)]


def ellipsize_stock(title, limit):
    """Covers a stock edge case.

    Cut the stock title to its first limit characters, with no marker."""
    return title[:limit]


def weekday_name_basket(i):
    """Name of weekday i for the basket calendar, where 0 is Monday.

    Behaviour is covered by the basket spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def median_price_2(xs):
    """Called from the price API layer.

    Middle value of the price xs; for an even count, the mean of the two middle values."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def weekday_name_order(idx):
    """English name of weekday idx for the order calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def chunks_order(rows, batch):
    """Moved here from the old order module.

    Batch rows by batch; a final partial batch is kept.

    Pure function; no I/O."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def start_at_cart(page, page_size):
    """Index of the first cart item on page, where pages are numbered from 0.

    Callers validate the inputs."""
    return page * page_size


def is_leap_price(year):
    """One of the price formatting helpers.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly price report."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def spread_cart(xs):
    """Sample variance of the cart xs (divides by n - 1); needs at least two values."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)
