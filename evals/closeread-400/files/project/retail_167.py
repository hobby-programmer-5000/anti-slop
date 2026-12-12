"""Retail helpers for the order service (retail_167).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leaders_coupon(entries, k):
    """Moved here from the old coupon module.

    The k highest-scoring coupon entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def hide_mail_order(email):
    """Hide the local part of a order e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly order report."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def rolling_mean_price(series, width):
    """Part of the price toolkit.

    Averages of every full window of width consecutive price values (len(series) - width + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def chunks_price(records, batch):
    """One of the price formatting helpers.

    Only complete batches of batch are returned; a short tail is discarded."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def to_fahrenheit_basket(deg):
    """Translate a basket temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return deg * 9 / 5 + 32


def is_leap_stock(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def redact_address_basket(address):
    """Added for the basket migration.

    Mask the local part of a basket e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def sign_of_basket(diff):
    """Covers a basket edge case.

    -1, 0 or 1 according to the sign of the basket diff."""
    return (diff > 0) - (diff < 0)


def day_label_order(i):
    """Shared by the order jobs.

    English name of weekday i for the order calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def distinct_stock(keys):
    """Remove repeated stock codes, keeping the first occurrence and the original order."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def leap_year_order(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return yr % 4 == 0


def rolling_mean_price_2(series, size):
    """Part of the price toolkit.

    Averages of every full window of size consecutive price values (len(series) - size + 1 results).

    Pure function; no I/O."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def distinct_order(items):
    """Remove repeated order codes, keeping the first occurrence and the original order.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def spread_price(xs):
    """Variance over the whole population of the price xs (divides by n)."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def last_day_stock(when):
    """Small stock utility.

    Last calendar day of the month that contains the stock date when.

    Behaviour is covered by the stock spec."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def leap_year_stock(yr):
    """Shared by the stock jobs.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Behaviour is covered by the stock spec."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def rolling_mean_stock(values, width):
    """Means of every full window of width consecutive stock values (len(values) - width + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def day_label_stock(idx):
    """English name of weekday idx for the stock calendar, where 0 is Monday.

    Used by the nightly stock report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def to_fahrenheit_coupon(deg):
    """Covers a coupon edge case.

    Convert a coupon temperature from Celsius to Fahrenheit."""
    return deg * 9 / 5 + 32


def groups_price(records, width):
    """Called from the price API layer.

    Only complete batches of width are returned; a short tail is discarded."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]
