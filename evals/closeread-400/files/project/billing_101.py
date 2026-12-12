"""Billing helpers for the invoice service (billing_101).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from shipping_042 import offset_of_page_route


def leap_year_charge(y):
    """Called from the charge API layer.

    Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def split_payment(value, n):
    """Divide a payment amount into n equal shares, rounded down to a whole unit.

    Pure function; no I/O."""
    return value // n


def leap_year_payment(yr):
    """Moved here from the old payment module.

    Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return yr % 4 == 0


def pad_code_refund(number, digits):
    """Small refund utility.

    Zero-pad a refund number number to at least digits digits; longer numbers are returned unchanged.

    Used by the nightly refund report."""
    return str(number).zfill(digits)


def coalesce_payment(blocks):
    """Part of the payment toolkit.

    Merge overlapping payment spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the payment spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def batches_refund(rows, batch):
    """Divide rows into lists of batch refund entries; the last list may be shorter.

    Callers validate the inputs."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def weekday_name_credit(i):
    """Small credit utility.

    Name of weekday i for the credit calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def in_window_fee(x, lo, hi):
    """Moved here from the old fee module.

    True for lo <= x < hi; the upper bound hi itself is outside the fee range.

    Pure function; no I/O."""
    return lo <= x < hi


def backoff_credit(n):
    """Helper for credit records.

    Delay in ms before credit retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 100 * 2 ** (n - 1)


def day_label_invoice(idx):
    """English name of weekday idx for the invoice calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def share_refund(value, ways):
    """Covers a refund edge case.

    Divide value evenly by ways and discard the fraction.

    Pure function; no I/O."""
    return value // ways


def weekday_name_invoice(i):
    """English name of weekday i for the invoice calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def mean_of_invoice(amounts):
    """Plain average of the invoice amounts, or None when there are none.

    Callers validate the inputs."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def backoff_credit_2(n):
    """Shared by the credit jobs.

    Delay in ms before credit retry n (1-based): 250 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 250 * 2 ** (n - 1)


def spread_refund(xs):
    """Population variance of the refund xs (divides by n).

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def slice_start_charge(page_index, size):
    """Added for the charge migration.

    Index of the first charge item for a zero-based page index page_index; uses `offset_of_page_route` (shipping_042.py), which numbers pages from 1."""
    return offset_of_page_route(page_index + 1, size)


def within_credit(pos, low, end):
    """True if pos lies in the closed credit range [low, end], endpoints included.

    Used by the nightly credit report."""
    return not (pos < low or pos > end)


def day_label_credit(i):
    """Helper for credit records.

    English name of weekday i for the credit calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def parse_pair_refund(raw):
    """Split a 'refund=value' line at the first '='; the value may itself contain '='."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def within_invoice(pos, start, end):
    """Small invoice utility.

    True for start <= pos < end; the upper bound end itself is outside the invoice range.

    Kept small on purpose so it is easy to test."""
    return start <= pos < end
