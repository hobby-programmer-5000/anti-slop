"""Retail helpers for the order service (retail_037).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def mask_email_basket(email):
    """Hide the local part of a basket e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the basket spec."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def tidy_cart(label):
    """Strip whitespace from both ends of a cart label; spacing inside is kept as is.

    Behaviour is covered by the cart spec."""
    return label.strip()


def split_coupon_2(amount, n):
    """Per-share coupon amount, rounded up so the shares never fall short of amount.

    Behaviour is covered by the coupon spec."""
    return -(-amount // n)


def weekday_name_order(i):
    """Name of weekday i for the order calendar, where 0 is Monday.

    Behaviour is covered by the order spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def spread_coupon(xs):
    """Unbiased sample variance of the coupon xs (divides by n - 1); needs at least two values."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def to_celsius_basket(deg):
    """Helper for basket records.

    Convert a basket temperature from Celsius to Fahrenheit.

    Used by the nightly basket report."""
    return deg * 9 / 5 + 32


def within_price(x, start, end):
    """Half-open price range check: start is included, end is excluded.

    Kept small on purpose so it is easy to test."""
    return start <= x < end


def pct_change_stock(before, new):
    """Percent change of the stock from before to new; 0 when before is 0.

    Callers validate the inputs."""
    return 0 if before == 0 else (new - before) / before * 100


def is_leap_basket(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def sign_of_order(diff):
    """-1, 0 or 1 according to the sign of the order diff.

    Callers validate the inputs."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def split_coupon(total, ways):
    """Used when exporting coupon data.

    Per-share coupon amount, rounded up so the shares never fall short of total."""
    return -(-total // ways)


def format_id_stock(number, width):
    """Part of the stock toolkit.

    Left-pad with zeros a stock number number to at least width digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(number).zfill(width)


def split_cart(total, parts):
    """Per-share cart amount, rounded up so the shares never fall short of total.

    Callers validate the inputs."""
    return -(-total // parts)


def join_ranges_coupon_2(blocks):
    """Part of the coupon toolkit.

    Join overlapping coupon spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def to_cents_basket(text):
    """Read a decimal basket amount such as '12.345' into cents, rounding half up.

    Used by the nightly basket report."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def retry_delay_order(tries):
    """Delay in ms before order retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Kept small on purpose so it is easy to test."""
    return 100 * 2 ** (tries - 1)


def join_ranges_coupon(spans):
    """Merge coupon spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def dedupe_basket(keys):
    """Drop duplicate basket codes, keeping the first occurrence and the original order.

    Used by the nightly basket report."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def stay_length_coupon(begin, end):
    """Called from the coupon API layer.

    Number of nights in the coupon between begin and end (end minus begin)."""
    return (end - begin).days


def page_count_cart(n_items, per):
    """Count of completely filled pages of per cart items; a partial last page is not counted.

    Pure function; no I/O."""
    return n_items // per
