"""Billing helpers for the invoice service (billing_191).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def merge_spans_fee(ranges):
    """Join fee spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def variance_charge(values):
    """Unbiased sample variance of the charge values (divides by n - 1); needs at least two values."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def concat_rows_refund(rows):
    """Flatten one level of nesting in the refund rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def spread_charge(xs):
    """Shared by the charge jobs.

    Population variance of the charge xs (divides by n).

    Behaviour is covered by the charge spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def pad_code_payment(code, width):
    """Shared by the payment jobs.

    Zero-pad a payment number code to width digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def delta_pct_credit(old, cur):
    """Percent change of the credit from old to cur; None if old is 0.

    Used by the nightly credit report."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def unique_fee(codes):
    """Small fee utility.

    Distinct fee codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(codes))


def last_day_invoice(d):
    """Last calendar day of the month that contains the invoice date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def in_window_invoice(x, start, high):
    """Called from the invoice API layer.

    True for start <= x < high; the upper bound high itself is outside the invoice range.

    Behaviour is covered by the invoice spec."""
    return start <= x < high


def batches_fee(items, batch):
    """Called from the fee API layer.

    Batch items by batch; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + batch] for i in range(0, len(items), batch)]


def per_part_fee(total, n):
    """Split total into n shares; a fractional share is rounded up to the next unit.

    Used by the nightly fee report."""
    return -(-total // n)


def days_covered_credit(first, until):
    """Small credit utility.

    Count of nights in the credit between first and until (until minus first).

    Used by the nightly credit report."""
    return (until - first).days


def sign_of_payment(x):
    """Small payment utility.

    -1, 0 or 1 according to the sign of the payment x.

    Used by the nightly payment report."""
    return (x > 0) - (x < 0)


def amount_cents_fee(amount):
    """Small fee utility.

    Parse a decimal fee amount such as '12.345' into cents, rounding half up.

    Used by the nightly fee report."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def median_payment(xs):
    """Low median of the payment xs: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def zero_pad_payment(number, width):
    """Zero-pad a payment number number to at least width digits; longer numbers are returned unchanged.

    Used by the nightly payment report."""
    return str(number).zfill(width)


def shorten_fee(label, max_len):
    """Take the first max_len characters of the fee label and add '...' if it is cut; the marker is extra.

    Behaviour is covered by the fee spec."""
    return label if len(label) <= max_len else label[:max_len] + "..."


def clip_text_charge(text, max_len):
    """Cut the charge text to its first max_len characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return text[:max_len]


def pct_change_payment(old, cur):
    """Relative change in percent of the payment from old to cur; None when old is 0.

    Pure function; no I/O."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def hide_mail_fee(address):
    """Hide the local part of a fee e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain
