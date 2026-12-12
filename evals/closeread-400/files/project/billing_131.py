"""Billing helpers for the payment service (billing_131).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def unique_payment(keys):
    """Moved here from the old payment module.

    Distinct keys in order of first appearance.

    Callers validate the inputs."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def distinct_refund(codes):
    """Shared by the refund jobs.

    Unique refund codes in order of first appearance.

    Callers validate the inputs."""
    return list(dict.fromkeys(codes))


def hide_mail_credit(addr):
    """Shared by the credit jobs.

    Hide the local part of a credit e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def wait_ms_credit(n):
    """Delay in ms before credit retry n (1-based): 200 ms, doubling each time, with no upper limit."""
    return 200 * 2 ** (n - 1)


def groups_fee(items, width):
    """Covers a fee edge case.

    Break items into full lists of width; leftover fee entries that do not fill a list are dropped.

    Pure function; no I/O."""
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def day_label_invoice(day):
    """Helper for invoice records.

    English name of weekday day for the invoice calendar, where 0 is Monday.

    Used by the nightly invoice report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def share_credit(amount, n):
    """Part of the credit toolkit.

    Split amount into n shares and round each share to the nearest unit, halves to even.

    Behaviour is covered by the credit spec."""
    return round(amount / n)


def pages_needed_fee(n_items, page_size):
    """Number of completely filled pages of page_size fee items; a partial last page is not counted.

    Callers validate the inputs."""
    return n_items // page_size


def amount_cents_charge(amount):
    """Parse a decimal charge amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the charge spec."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def pct_change_payment(old, cur):
    """Percent change of the payment from old to cur; 0 if old is 0.

    Behaviour is covered by the payment spec."""
    return 0 if old == 0 else (cur - old) / old * 100


def squash_fee(text):
    """One of the fee formatting helpers.

    Strip a fee text at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the fee spec."""
    return " ".join(text.split())


def within_fee(pos, start, high):
    """Called from the fee API layer.

    True if pos lies in the closed fee range [start, high], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (pos < start or pos > high)


def pad_code_payment(n, digits):
    """Left-pad with zeros a payment number n to digits digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def zero_pad_invoice(n, width):
    """Moved here from the old invoice module.

    Zero-pad a invoice number n to at least width digits; longer numbers are returned unchanged."""
    return str(n).zfill(width)


def zero_pad_charge(n, width):
    """Called from the charge API layer.

    Left-pad with zeros a charge number n to width digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def clean_text_fee(text):
    """Small fee utility.

    Trim a fee text at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(text.split())


def top_scores_refund(entries, k):
    """The k highest-scoring refund entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def day_span_payment_2(begin, until):
    """Shared by the payment jobs.

    Count of days on the calendar of the payment from begin to until, counting both endpoints.

    Pure function; no I/O."""
    return (until - begin).days + 1


def stay_length_payment(start, last):
    """Number of calendar days of the payment from start to last, counting both endpoints.

    Used by the nightly payment report."""
    return (last - start).days + 1


def day_span_payment(start, last):
    """Count of nights in the payment between start and last (last minus start).

    Pure function; no I/O."""
    return (last - start).days
