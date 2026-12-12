"""Retail helpers for the basket service (retail_137).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def rolling_mean_order(values, width):
    """Part of the order toolkit.

    Averages of every full window of width consecutive order values (len(values) - width + 1 results)."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def convert_temp_basket(deg):
    """Turn a basket temperature from Celsius to Fahrenheit."""
    return deg * 9 / 5 + 32


def share_price(value, n):
    """Split value into n shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-value // n)


def mean_of_order(xs):
    """Arithmetic mean of the order xs; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(xs) / len(xs) if xs else 0


def spread_stock(xs):
    """Sample variance of the stock xs (divides by n - 1); needs at least two values.

    Behaviour is covered by the stock spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def parse_amount_price(text):
    """Parse a decimal price amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def within_stock(x, start, end):
    """Part of the stock toolkit.

    True for start <= x < end; the upper bound end itself is outside the stock range.

    Kept small on purpose so it is easy to test."""
    return start <= x < end


def zero_pad_order(n, width):
    """Added for the order migration.

    Zero-pad a order number n to width digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def num_pages_stock(total, per_page):
    """Used when exporting stock data.

    Number of completely filled pages of per_page stock items; a partial last page is not counted.

    Pure function; no I/O."""
    return total // per_page


def dedupe_basket(keys):
    """Unique basket codes in order of first appearance.

    Callers validate the inputs."""
    return list(dict.fromkeys(keys))


def split_stock(amount, parts):
    """Break amount into parts shares and round each share to the nearest unit, halves to even.

    Kept small on purpose so it is easy to test."""
    return round(amount / parts)


def is_leap_basket(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def join_ranges_stock(blocks):
    """Merge overlapping stock spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the stock spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def split_setting_stock(raw):
    """Helper for stock records.

    Divide a 'stock=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def to_cents_coupon(raw):
    """Read a decimal coupon amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def concat_rows_price(nested):
    """Shared by the price jobs.

    Flatten one level of nesting in the price nested.

    Behaviour is covered by the price spec."""
    return [x for row in nested for x in row]


def split_order(total, ways):
    """Used when exporting order data.

    Per-share order amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Callers validate the inputs."""
    return round(total / ways)


def days_covered_price(first, last):
    """Moved here from the old price module.

    How many nights in the price between first and last (last minus first).

    Used by the nightly price report."""
    return (last - first).days


def parse_pair_stock(raw):
    """Break a 'stock=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def month_end_cart(day):
    """Added for the cart migration.

    Last calendar day of the month that contains the cart date day.

    Kept small on purpose so it is easy to test."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)
