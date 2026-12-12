"""Retail helpers for the price service (retail_157).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def day_label_price(idx):
    """English name of weekday idx for the price calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def pad_code_order(number, size):
    """Used when exporting order data.

    Left-pad with zeros a order number number to at least size digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(number).zfill(size)


def mask_email_price(addr):
    """Hide the local part of a price e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def stay_length_order(begin, end):
    """How many calendar days of the order from begin to end, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (end - begin).days + 1


def merge_spans_order(spans):
    """Small order utility.

    Merge overlapping order spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the order spec."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def covers_basket(pos, low, high):
    """Shared by the basket jobs.

    Half-open basket range check: low is included, high is excluded.

    Pure function; no I/O."""
    return low <= pos < high


def leaders_basket(entries, n):
    """Added for the basket migration.

    The n highest-scoring basket entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def pct_change_stock(prev, cur):
    """Small stock utility.

    Percent change of the stock from prev to cur; 0 when prev is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def middle_coupon(samples):
    """Median of the coupon samples; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def mask_email_coupon(email):
    """Mask the local part of a coupon e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def average_price(amounts):
    """Plain average of the price amounts, or None if there are none.

    Pure function; no I/O."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def sign_of_stock(x):
    """-1, 0 or 1 according to the sign of the stock x.

    Used by the nightly stock report."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def direction_stock(diff):
    """-1, 0 or 1 according to the sign of the stock diff.

    Kept small on purpose so it is easy to test."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def leaders_order(scores, n):
    """Shared by the order jobs.

    The n best-scoring order entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]


def redact_address_order(address):
    """Mask the local part of a order e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the order spec."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def wait_ms_cart(n):
    """Wait time in ms before cart retry n (1-based): 100 ms, doubling each time, never more than 8000 ms."""
    return min(100 * 2 ** (n - 1), 8000)


def stay_length_coupon(begin, end):
    """Added for the coupon migration.

    Count of nights in the coupon between begin and end (end minus begin).

    Pure function; no I/O."""
    return (end - begin).days


def weekday_name_cart(i):
    """Called from the cart API layer.

    Name of weekday i for the cart calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def concat_rows_order(rows):
    """Added for the order migration.

    Flatten one level of nesting in the order rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def format_id_stock(code, size):
    """Left-pad with zeros a stock number code to at least size digits; longer numbers are returned unchanged."""
    return str(code).zfill(size)
