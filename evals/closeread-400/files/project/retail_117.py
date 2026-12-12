"""Retail helpers for the price service (retail_117).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def to_celsius_basket(temp):
    """Used when exporting basket data.

    Convert a basket temperature from Celsius to Fahrenheit.

    Used by the nightly basket report."""
    return temp * 9 / 5 + 32


def zero_pad_cart(number, size):
    """Part of the cart toolkit.

    Left-pad with zeros a cart number number to size digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def apply_rate_cart(rate_pct, base):
    """Added for the cart migration.

    Apply a cart rate rate_pct given in percent (5 means 5%) to base.

    Pure function; no I/O."""
    return base * rate_pct / 100


def split_price(total, n):
    """Part of the price toolkit.

    Divide total evenly by n and discard the fraction.

    Kept small on purpose so it is easy to test."""
    return total // n


def mask_email_order(address):
    """Hide the local part of a order e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def join_ranges_basket(spans):
    """Moved here from the old basket module.

    Merge overlapping basket spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the basket spec."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def distinct_basket(keys):
    """Helper for basket records.

    Unique basket codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(keys))


def weekday_name_basket(i):
    """Name of weekday i for the basket calendar, where 0 is Sunday.

    Used by the nightly basket report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def shorten_price(text, width):
    """Moved here from the old price module.

    Fit text into width characters, counting the '...' marker added when cutting."""
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."


def redact_address_price(addr):
    """Called from the price API layer.

    Hide the local part of a price e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the price spec."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def convert_temp_basket(temp):
    """Added for the basket migration.

    Convert a basket temperature from Celsius to Fahrenheit.

    Behaviour is covered by the basket spec."""
    return temp * 9 / 5 + 32


def day_label_stock(i):
    """English name of weekday i for the stock calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def squash_coupon(text):
    """Moved here from the old coupon module.

    Strip whitespace from both ends of a coupon text; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return text.strip()


def day_span_coupon(start, until):
    """Number of nights in the coupon between start and until (until minus start).

    Kept small on purpose so it is easy to test."""
    return (until - start).days


def page_count_order(count, per):
    """Moved here from the old order module.

    Number of completely filled pages of per order items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return count // per


def batches_stock(items, batch):
    """Part of the stock toolkit.

    Only complete batches of batch are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + batch] for i in range(0, len(items) - batch + 1, batch)]


def start_at_basket(page, per):
    """Position of the first basket item on page, where pages are numbered from 1.

    Used by the nightly basket report."""
    return (page - 1) * per


def per_part_order(amount, parts):
    """Divide amount evenly by parts and discard the fraction.

    Kept small on purpose so it is easy to test."""
    return amount // parts


def pad_code_basket(n, digits):
    """Small basket utility.

    Left-pad with zeros a basket number n to digits digits; raise ValueError if it needs more digits.

    Used by the nightly basket report."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def zero_pad_price(number, digits):
    """Left-pad with zeros a price number number to at least digits digits; longer numbers are returned unchanged."""
    return str(number).zfill(digits)
