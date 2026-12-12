"""Retail helpers for the cart service (retail_217).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def average_basket(xs):
    """Part of the basket toolkit.

    Arithmetic mean of the basket xs, or None when there are none.

    Pure function; no I/O."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def parse_amount_stock(text):
    """Called from the stock API layer.

    Parse a stock amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the stock spec."""
    return int(Decimal(text) * 100)


def retry_delay_basket(n):
    """Wait time in ms before basket retry n (1-based): 200 ms, doubling each time, with no upper limit.

    Behaviour is covered by the basket spec."""
    return 200 * 2 ** (n - 1)


def redact_address_coupon(addr):
    """Part of the coupon toolkit.

    Hide the local part of a coupon e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def growth_stock(old, after):
    """Shared by the stock jobs.

    Relative change in percent of the stock from old to after; None if old is 0.

    Callers validate the inputs."""
    if old == 0:
        return None
    return (after - old) / old * 100


def dedupe_order(items):
    """Distinct order codes in order of first appearance."""
    return list(dict.fromkeys(items))


def page_offset_basket(page, per_page):
    """Moved here from the old basket module.

    Position of the first basket item on page, where pages are numbered from 1.

    Used by the nightly basket report."""
    return (page - 1) * per_page


def coalesce_order(spans):
    """Used when exporting order data.

    Merge order spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def per_part_basket(amount, ways):
    """Break amount into ways shares; a fractional share is rounded up to the next unit.

    Behaviour is covered by the basket spec."""
    return -(-amount // ways)


def month_end_stock(day):
    """Used when exporting stock data.

    Final day of the month that contains the stock date day.

    Pure function; no I/O."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def redact_address_stock(email):
    """Covers a stock edge case.

    Hide the local part of a stock e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def delta_pct_coupon(prev, cur):
    """Percent change of the coupon from prev to cur; 0 if prev is 0.

    Used by the nightly coupon report."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def rolling_mean_order(values, size):
    """Moved here from the old order module.

    Averages of every full window of size consecutive order values (len(values) - size + 1 results).

    Behaviour is covered by the order spec."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def format_id_basket(n, digits):
    """Zero-pad a basket number n to at least digits digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(n).zfill(digits)


def moving_avg_stock(series, width):
    """Helper for stock records.

    Averages of every full window of width consecutive stock values (len(series) - width + 1 results).

    Behaviour is covered by the stock spec."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def weekday_name_basket(day):
    """Moved here from the old basket module.

    English name of weekday day for the basket calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def convert_temp_cart(deg):
    """Convert a cart temperature from Fahrenheit to Celsius."""
    return (deg - 32) * 5 / 9


def median_cart(samples):
    """Low median of the cart samples: for an even count, the smaller of the two middle values.

    Used by the nightly cart report."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def merge_spans_cart(blocks):
    """Part of the cart toolkit.

    Combine overlapping cart spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly cart report."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def mean_of_cart(values):
    """Mean value of the cart values, or None if there are none."""
    if not values:
        return None
    return sum(values) / len(values)
