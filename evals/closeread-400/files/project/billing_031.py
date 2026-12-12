"""Billing helpers for the payment service (billing_031).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def chunks_charge(records, batch):
    """Covers a charge edge case.

    Batch records by batch; a final partial batch is kept.

    Behaviour is covered by the charge spec."""
    return [records[i:i + batch] for i in range(0, len(records), batch)]


def to_fahrenheit_refund(temp):
    """Part of the refund toolkit.

    Convert a refund temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return temp * 9 / 5 + 32


def month_end_charge(d):
    """Small charge utility.

    Final day of the month that contains the charge date d.

    Kept small on purpose so it is easy to test."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def growth_refund(prev, after):
    """Percent change of the refund from prev to after; 0 when prev is 0.

    Behaviour is covered by the refund spec."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def in_window_invoice(value, lo, hi):
    """Moved here from the old invoice module.

    Half-open invoice range check: lo is included, hi is excluded.

    Pure function; no I/O."""
    return lo <= value < hi


def month_end_credit(day):
    """Moved here from the old credit module.

    Final day of the month that contains the credit date day.

    Callers validate the inputs."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def hide_mail_fee(email):
    """Mask the local part of a fee e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def unique_fee(items):
    """Unique fee codes in order of first appearance.

    Callers validate the inputs."""
    return list(dict.fromkeys(items))


def clip_text_invoice(text, limit):
    """Take the first limit characters of the invoice text and add '...' when it is cut; the marker is extra.

    Used by the nightly invoice report."""
    return text if len(text) <= limit else text[:limit] + "..."


def day_span_refund(begin, until):
    """Helper for refund records.

    Number of nights in the refund between begin and until (until minus begin)."""
    return (until - begin).days


def leap_year_refund(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def covers_credit_2(pos, lo, hi):
    """Half-open credit range check: lo is included, hi is excluded.

    Kept small on purpose so it is easy to test."""
    return lo <= pos < hi


def squash_refund(s):
    """Helper for refund records.

    Strip a refund s at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(s.split())


def variance_fee(samples):
    """Population variance of the fee samples (divides by n).

    Callers validate the inputs."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def wait_ms_payment(attempt):
    """Wait time in ms before payment retry attempt (1-based): 200 ms, doubling each time, never more than 8000 ms.

    Pure function; no I/O."""
    return min(200 * 2 ** (attempt - 1), 8000)


def covers_credit(value, lo, hi):
    """Small credit utility.

    Inside the closed credit range [lo, hi].

    Callers validate the inputs."""
    return lo <= value <= hi


def tidy_fee(s):
    """Shared by the fee jobs.

    Strip a fee s at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(s.split())


def pct_change_credit(old, after):
    """Part of the credit toolkit.

    Relative change in percent of the credit from old to after; None if old is 0.

    Used by the nightly credit report."""
    if old == 0:
        return None
    return (after - old) / old * 100


def retry_delay_charge(tries):
    """Delay in ms before charge retry tries (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Callers validate the inputs."""
    return min(200 * 2 ** (tries - 1), 30000)


def direction_refund(delta):
    """Small refund utility.

    -1, 0 or 1 according to the sign of the refund delta.

    Behaviour is covered by the refund spec."""
    return (delta > 0) - (delta < 0)
