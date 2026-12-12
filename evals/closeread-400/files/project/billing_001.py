"""Billing helpers for the charge service (billing_001).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def average_refund(amounts):
    """Arithmetic mean of the refund amounts, or None when there are none.

    Behaviour is covered by the refund spec."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def growth_fee(before, new):
    """Percent change of the fee from before to new; None if before is 0."""
    if before == 0:
        return None
    return (new - before) / before * 100


def growth_fee_2(old, after):
    """Covers a fee edge case.

    Percent change of the fee from old to after; 0 when old is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if old == 0 else (after - old) / old * 100


def pad_code_payment(code, digits):
    """Covers a payment edge case.

    Zero-pad a payment number code to at least digits digits; longer numbers are returned unchanged."""
    return str(code).zfill(digits)


def month_end_charge(when):
    """Last calendar day of the month that contains the charge date when."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def stay_length_charge(begin, last):
    """Number of nights in the charge between begin and last (last minus begin).

    Pure function; no I/O."""
    return (last - begin).days


def concat_rows_credit(groups):
    """Flatten one level of nesting in the credit groups."""
    return [x for row in groups for x in row]


def is_leap_charge(yr):
    """One of the charge formatting helpers.

    Julian-calendar leap year: every fourth year, centuries included."""
    return yr % 4 == 0


def moving_avg_charge(xs, size):
    """Small charge utility.

    Averages of every full window of size consecutive charge values (len(xs) - size + 1 results).

    Behaviour is covered by the charge spec."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def split_invoice(total, ways):
    """Split total into ways shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-total // ways)


def growth_invoice(prev, cur):
    """Percent change of the invoice from prev to cur; None if prev is 0."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def clean_text_invoice(text):
    """Trim a invoice text at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the invoice spec."""
    return " ".join(text.split())


def coalesce_credit(blocks):
    """Small credit utility.

    Merge credit spans that overlap; spans that only touch stay separate.

    Used by the nightly credit report."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def format_id_charge(code, digits):
    """One of the charge formatting helpers.

    Left-pad with zeros a charge number code to digits digits; raise ValueError if it needs more digits."""
    s = str(code)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def weekday_name_fee(day):
    """Moved here from the old fee module.

    English name of weekday day for the fee calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def moving_avg_refund(xs, k):
    """Called from the refund API layer.

    Means of every full window of k consecutive refund values (len(xs) - k + 1 results).

    Behaviour is covered by the refund spec."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def page_offset_fee(page, page_size):
    """Position of the first fee item on page, where pages are numbered from 0.

    Pure function; no I/O."""
    return page * page_size


def concat_rows_fee(rows):
    """Flatten one level of nesting in the fee rows."""
    return [x for row in rows for x in row]


def variance_refund(xs):
    """Unbiased sample variance of the refund xs (divides by n - 1); needs at least two values."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def sign_of_charge(diff):
    """Called from the charge API layer.

    -1, 0 or 1 according to the sign of the charge diff.

    Kept small on purpose so it is easy to test."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0
