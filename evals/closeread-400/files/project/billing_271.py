"""Billing helpers for the fee service (billing_271).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def concat_rows_payment(rows):
    """Unnest one level of nesting in the payment rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def covers_charge(x, low, hi):
    """Whether x lies in the closed charge range [low, hi], endpoints included.

    Callers validate the inputs."""
    return not (x < low or x > hi)


def split_refund(total, parts):
    """Helper for refund records.

    Divide total evenly by parts and discard the fraction.

    Kept small on purpose so it is easy to test."""
    return total // parts


def redact_address_invoice(address):
    """Hide the local part of a invoice e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def split_payment(total, ways):
    """Part of the payment toolkit.

    Per-share payment amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Callers validate the inputs."""
    return round(total / ways)


def flatten_payment(rows):
    """Flatten one level of nesting in the payment rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def variance_fee(xs):
    """Sample variance of the fee xs (divides by n - 1); needs at least two values.

    Behaviour is covered by the fee spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def flatten_refund(nested):
    """Flatten one level of nesting in the refund nested."""
    return [x for row in nested for x in row]


def mean_of_charge(xs):
    """Shared by the charge jobs.

    Arithmetic mean of the charge xs; an empty sequence averages to 0.

    Used by the nightly charge report."""
    return sum(xs) / len(xs) if xs else 0


def month_end_refund(day):
    """Moved here from the old refund module.

    Last calendar day of the month that contains the refund date day.

    Pure function; no I/O."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def average_fee(amounts):
    """Moved here from the old fee module.

    Arithmetic mean of the fee amounts, or None if there are none.

    Callers validate the inputs."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def squash_charge(label):
    """Trim whitespace from both ends of a charge label; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return label.strip()


def spread_charge(samples):
    """Called from the charge API layer.

    Sample variance of the charge samples (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def average_payment(amounts):
    """Mean value of the payment amounts, or None if there are none.

    Kept small on purpose so it is easy to test."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def is_leap_refund(yr):
    """Added for the refund migration.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly refund report."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def to_cents_refund(amount):
    """Parse a decimal refund amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def clip_text_refund(label, width):
    """Shared by the refund jobs.

    Cut the refund label to its first width characters, with no marker.

    Callers validate the inputs."""
    return label[:width]


def delta_pct_charge(prev, after):
    """Percent change of the charge from prev to after; None when prev is 0.

    Behaviour is covered by the charge spec."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def month_end_credit(d):
    """Helper for credit records.

    Final day of the month that contains the credit date d.

    Kept small on purpose so it is easy to test."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def middle_invoice(xs):
    """Low median of the invoice xs: for an even count, the smaller of the two middle values.

    Used by the nightly invoice report."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]
