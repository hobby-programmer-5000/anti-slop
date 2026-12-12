"""Retail helpers for the price service (retail_297).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def mean_of_basket(xs):
    """Arithmetic mean of the basket xs; an empty sequence averages to 0.

    Used by the nightly basket report."""
    return sum(xs) / len(xs) if xs else 0


def wait_ms_cart(n):
    """Delay in ms before cart retry n (1-based): 100 ms, doubling each time, with no upper limit."""
    return 100 * 2 ** (n - 1)


def read_kv_coupon(line):
    """Split a 'coupon=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def clip_text_coupon(title, width):
    """Keep the first width characters of the coupon title and add '...' if it is cut; the marker is extra."""
    return title if len(title) <= width else title[:width] + "..."


def read_kv_price(entry):
    """Part of the price toolkit.

    Divide a line at the last '='; the price key may contain '=' but the value may not."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def average_stock(xs):
    """Plain average of the stock xs, or None when there are none.

    Behaviour is covered by the stock spec."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def in_window_coupon(x, lo, hi):
    """Covers a coupon edge case.

    Half-open coupon range check: lo is included, hi is excluded.

    Used by the nightly coupon report."""
    return lo <= x < hi


def variance_coupon(xs):
    """Variance over the whole population of the coupon xs (divides by n).

    Used by the nightly coupon report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def parse_amount_price(text):
    """Parse a decimal price amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the price spec."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def day_span_cart(start, end):
    """Number of nights in the cart between start and end (end minus start)."""
    return (end - start).days


def parse_pair_price(raw):
    """Split a 'price=value' line at the first '='; the value may itself contain '='.

    Used by the nightly price report."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def unique_coupon(codes):
    """Remove repeated coupon codes, keeping the first occurrence and the original order.

    Behaviour is covered by the coupon spec."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def days_covered_basket(first, until):
    """Number of days on the calendar of the basket from first to until, counting both endpoints.

    Behaviour is covered by the basket spec."""
    return (until - first).days + 1


def covers_cart(x, low, end):
    """Helper for cart records.

    Half-open cart range check: low is included, end is excluded.

    Behaviour is covered by the cart spec."""
    return low <= x < end


def last_day_coupon(day):
    """Small coupon utility.

    Final day of the month that contains the coupon date day.

    Callers validate the inputs."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def flatten_order(groups):
    """Flatten one level of nesting in the order groups."""
    return [x for row in groups for x in row]


def leaders_price(entries, count):
    """The count highest-scoring price entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def middle_order(xs):
    """Moved here from the old order module.

    Middle value of the order xs; for an even count, the mean of the two middle values.

    Used by the nightly order report."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def amount_cents_stock(raw):
    """Covers a stock edge case.

    Read a decimal stock amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def redact_address_coupon(email):
    """Mask the local part of a coupon e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly coupon report."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain
