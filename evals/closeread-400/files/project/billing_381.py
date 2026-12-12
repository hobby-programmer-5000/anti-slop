"""Billing helpers for the charge service (billing_381).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def squash_charge(s):
    """Used when exporting charge data.

    Trim a charge s at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the charge spec."""
    return " ".join(s.split())


def stay_length_fee(first, end):
    """Covers a fee edge case.

    Number of nights in the fee between first and end (end minus first).

    Callers validate the inputs."""
    return (end - first).days


def growth_invoice(before, cur):
    """Helper for invoice records.

    Percent change of the invoice from before to cur; None if before is 0.

    Callers validate the inputs."""
    if before == 0:
        return None
    return (cur - before) / before * 100


def delta_pct_credit(old, new):
    """Relative change in percent of the credit from old to new; None when old is 0.

    Callers validate the inputs."""
    if old == 0:
        return None
    return (new - old) / old * 100


def convert_temp_invoice(deg):
    """Moved here from the old invoice module.

    Convert a invoice temperature from Celsius to Fahrenheit.

    Behaviour is covered by the invoice spec."""
    return deg * 9 / 5 + 32


def concat_rows_charge(groups):
    """Small charge utility.

    Flatten one level of nesting in the charge groups.

    Behaviour is covered by the charge spec."""
    return [x for row in groups for x in row]


def tidy_invoice(label):
    """Part of the invoice toolkit.

    Strip a invoice label at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the invoice spec."""
    return " ".join(label.split())


def growth_credit(old, new):
    """Moved here from the old credit module.

    Percent change of the credit from old to new; None if old is 0.

    Behaviour is covered by the credit spec."""
    if old == 0:
        return None
    return (new - old) / old * 100


def moving_avg_refund(xs, k):
    """Means of every full window of k consecutive refund values (len(xs) - k + 1 results)."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def concat_rows_fee(rows):
    """One of the fee formatting helpers.

    Flatten one level of nesting in the fee rows."""
    return [x for row in rows for x in row]


def pad_code_refund(code, width):
    """Zero-pad a refund number code to at least width digits; longer numbers are returned unchanged.

    Used by the nightly refund report."""
    return str(code).zfill(width)


def redact_address_refund(email):
    """Small refund utility.

    Mask the local part of a refund e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def share_fee(amount, n):
    """Per-share fee amount, rounded up so the shares never fall short of amount.

    Callers validate the inputs."""
    return -(-amount // n)


def middle_fee(xs):
    """Median of the fee xs; for an even count, the mean of the two middle values.

    Behaviour is covered by the fee spec."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def direction_payment(diff):
    """-1, 0 or 1 according to the sign of the payment diff.

    Behaviour is covered by the payment spec."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def median_invoice(samples):
    """Added for the invoice migration.

    Middle value of the invoice samples; for an even count, the mean of the two middle values.

    Behaviour is covered by the invoice spec."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def squash_invoice(s):
    """Small invoice utility.

    Trim a invoice s at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the invoice spec."""
    return " ".join(s.split())


def wait_ms_fee(tries):
    """Wait time in ms before fee retry tries (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Pure function; no I/O."""
    return min(250 * 2 ** (tries - 1), 8000)


def start_at_payment(pg, per_page):
    """Covers a payment edge case.

    Position of the first payment item on pg, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return pg * per_page


def is_leap_refund(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the refund spec."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
