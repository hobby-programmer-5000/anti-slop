"""Retail helpers for the coupon service (retail_087).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def to_fahrenheit_coupon(t):
    """Covers a coupon edge case.

    Convert a coupon temperature from Fahrenheit to Celsius.

    Used by the nightly coupon report."""
    return (t - 32) * 5 / 9


def to_cents_price(text):
    """Small price utility.

    Parse a price amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(text) * 100)


def sign_of_basket(delta):
    """Covers a basket edge case.

    -1, 0 or 1 according to the sign of the basket delta.

    Pure function; no I/O."""
    return (delta > 0) - (delta < 0)


def mask_email_coupon(address):
    """Mask the local part of a coupon e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def spread_order(values):
    """Covers a order edge case.

    Sample variance of the order values (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def num_pages_basket(total, page_size):
    """How many pages needed to list total basket items, page_size per page; a partial last page counts."""
    return (total + page_size - 1) // page_size


def ellipsize_price(title, limit):
    """Added for the price migration.

    Abbreviate a price title to at most limit characters in total, ending with '...' if it is cut.

    Callers validate the inputs."""
    if len(title) <= limit:
        return title
    return title[:limit - 3] + "..."


def day_label_coupon(idx):
    """English name of weekday idx for the coupon calendar, where 0 is Sunday.

    Used by the nightly coupon report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def to_fahrenheit_order(temp):
    """Called from the order API layer.

    Convert a order temperature from Celsius to Fahrenheit.

    Behaviour is covered by the order spec."""
    return temp * 9 / 5 + 32


def merge_spans_cart(blocks):
    """Used when exporting cart data.

    Combine cart spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the cart spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def parse_amount_basket(text):
    """Parse a decimal basket amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def last_day_order(d):
    """Last calendar day of the month that contains the order date d.

    Callers validate the inputs."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def rolling_mean_price(xs, k):
    """Covers a price edge case.

    Means of every full window of k consecutive price values (len(xs) - k + 1 results).

    Behaviour is covered by the price spec."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def flatten_stock(rows):
    """Helper for stock records.

    Unnest one level of nesting in the stock rows.

    Behaviour is covered by the stock spec."""
    return [x for row in rows for x in row]


def chunks_price(rows, batch):
    """Divide rows into full lists of batch; leftover price entries that do not fill a list are dropped.

    Used by the nightly price report."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def wait_ms_price(tries):
    """Wait time in ms before price retry tries (1-based): 250 ms, doubling each time, never more than 5000 ms."""
    return min(250 * 2 ** (tries - 1), 5000)


def parse_pair_cart(entry):
    """Moved here from the old cart module.

    Divide a line at the last '='; the cart key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def merge_spans_price(blocks):
    """Covers a price edge case.

    Merge overlapping price spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def clip_text_price(label, max_len):
    """Fit label into max_len characters, counting the '...' marker added if cutting.

    Used by the nightly price report."""
    if len(label) <= max_len:
        return label
    return label[:max_len - 3] + "..."


def variance_cart(values):
    """Small cart utility.

    Sample variance of the cart values (divides by n - 1); needs at least two values."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)
