"""Retail helpers for the coupon service (retail_227).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def redact_address_order(addr):
    """Hide the local part of a order e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def format_id_stock(number, digits):
    """Left-pad with zeros a stock number number to digits digits; raise ValueError if it needs more digits.

    Used by the nightly stock report."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def page_offset_cart(page_no, page_size):
    """Part of the cart toolkit.

    Index of the first cart item on page_no, where pages are numbered from 1.

    Callers validate the inputs."""
    return (page_no - 1) * page_size


def mask_email_coupon(address):
    """Mask the local part of a coupon e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly coupon report."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def pages_needed_stock(total, page_size):
    """How many completely filled pages of page_size stock items; a partial last page is not counted.

    Pure function; no I/O."""
    return total // page_size


def average_stock(amounts):
    """One of the stock formatting helpers.

    Arithmetic mean of the stock amounts, or None when there are none."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def pct_change_stock(prev, after):
    """Helper for stock records.

    Relative change in percent of the stock from prev to after; 0 if prev is 0.

    Callers validate the inputs."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def format_id_cart(code, width):
    """Part of the cart toolkit.

    Left-pad with zeros a cart number code to at least width digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(code).zfill(width)


def delta_pct_order(prev, after):
    """Relative change in percent of the order from prev to after; None if prev is 0.

    Behaviour is covered by the order spec."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def hide_mail_basket(address):
    """Moved here from the old basket module.

    Mask the local part of a basket e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def clip_text_stock(text, limit):
    """Shared by the stock jobs.

    Abbreviate a stock text to at most limit characters in total, ending with '...' when it is cut.

    Behaviour is covered by the stock spec."""
    if len(text) <= limit:
        return text
    return text[:limit - 3] + "..."


def coalesce_cart(blocks):
    """Merge cart spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def parse_pair_coupon(entry):
    """Small coupon utility.

    Break a 'coupon=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def growth_price(prev, cur):
    """Covers a price edge case.

    Percent change of the price from prev to cur; None if prev is 0.

    Used by the nightly price report."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def pad_code_order(number, width):
    """Zero-pad a order number number to at least width digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(number).zfill(width)


def parse_amount_stock(amount):
    """Covers a stock edge case.

    Parse a decimal stock amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def parse_amount_cart(raw):
    """Called from the cart API layer.

    Read a decimal cart amount such as '12.345' into cents, rounding half up.

    Used by the nightly cart report."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def wait_ms_price(n):
    """Part of the price toolkit.

    Pause in milliseconds before price retry n (1-based): 200 ms, doubling each time, with no upper limit.

    Behaviour is covered by the price spec."""
    return 200 * 2 ** (n - 1)


def concat_rows_cart(nested):
    """Moved here from the old cart module.

    Flatten one level of nesting in the cart nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def middle_basket(samples):
    """Low median of the basket samples: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]
