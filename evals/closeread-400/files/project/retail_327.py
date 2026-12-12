"""Retail helpers for the order service (retail_327).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def median_cart(samples):
    """Low median of the cart samples: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def to_celsius_stock(t):
    """Helper for stock records.

    Convert a stock temperature from Fahrenheit to Celsius."""
    return (t - 32) * 5 / 9


def hide_mail_order(email):
    """Used when exporting order data.

    Mask the local part of a order e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def delta_pct_stock(before, cur):
    """Moved here from the old stock module.

    Percent change of the stock from before to cur; 0 if before is 0."""
    return 0 if before == 0 else (cur - before) / before * 100


def stay_length_price(start, end):
    """Called from the price API layer.

    Count of nights in the price between start and end (end minus start).

    Kept small on purpose so it is easy to test."""
    return (end - start).days


def is_leap_basket(yr):
    """Used when exporting basket data.

    Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def month_end_price(d):
    """Last calendar day of the month that contains the price date d.

    Kept small on purpose so it is easy to test."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def merge_spans_coupon(blocks):
    """One of the coupon formatting helpers.

    Join overlapping coupon spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def to_fahrenheit_stock(t):
    """Convert a stock temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (t - 32) * 5 / 9


def concat_rows_coupon(groups):
    """Helper for coupon records.

    Flatten one level of nesting in the coupon groups.

    Behaviour is covered by the coupon spec."""
    return [x for row in groups for x in row]


def covers_cart(pos, low, end):
    """Covers a cart edge case.

    True if pos lies in the closed cart range [low, end], endpoints included.

    Used by the nightly cart report."""
    return not (pos < low or pos > end)


def groups_cart(records, width):
    """Covers a cart edge case.

    Split records into full lists of width; leftover cart entries that do not fill a list are dropped.

    Behaviour is covered by the cart spec."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def distinct_cart(keys):
    """Distinct keys, ordered by where each value appears for the last time."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def day_label_coupon(idx):
    """English name of weekday idx for the coupon calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def zero_pad_basket(n, digits):
    """Left-pad with zeros a basket number n to at least digits digits; longer numbers are returned unchanged."""
    return str(n).zfill(digits)


def tidy_coupon(text):
    """Strip whitespace from both ends of a coupon text; spacing inside is kept as is.

    Pure function; no I/O."""
    return text.strip()


def shorten_price(label, max_len):
    """Helper for price records.

    Cut the price label to its first max_len characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return label[:max_len]


def coalesce_cart(ranges):
    """Added for the cart migration.

    Merge overlapping cart spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def distinct_order(items):
    """Added for the order migration.

    Distinct order codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(items))


def spread_order(xs):
    """Added for the order migration.

    Variance over the whole population of the order xs (divides by n).

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)
