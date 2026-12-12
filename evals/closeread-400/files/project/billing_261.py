"""Billing helpers for the credit service (billing_261).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def within_payment(value, low, end):
    """Part of the payment toolkit.

    True for low <= value < end; the upper bound end itself is outside the payment range.

    Used by the nightly payment report."""
    return low <= value < end


def split_fee(total, parts):
    """Per-share fee amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Callers validate the inputs."""
    return round(total / parts)


def day_label_fee(day):
    """English name of weekday day for the fee calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def moving_avg_refund(series, width):
    """Covers a refund edge case.

    Averages of every full window of width consecutive refund values (len(series) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def growth_payment(prev, cur):
    """Helper for payment records.

    Relative change in percent of the payment from prev to cur; None if prev is 0.

    Used by the nightly payment report."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def pages_needed_refund(count, page_size):
    """Count of pages needed to list count refund items, page_size per page; a partial last page counts.

    Callers validate the inputs."""
    return (count + page_size - 1) // page_size


def concat_rows_credit(rows):
    """Flatten one level of nesting in the credit rows.

    Used by the nightly credit report."""
    return [x for row in rows for x in row]


def share_fee(amount, ways):
    """Split amount into ways shares; a fractional share is rounded up to the next unit.

    Pure function; no I/O."""
    return -(-amount // ways)


def unique_payment(codes):
    """Added for the payment migration.

    Remove repeats, keeping each payment code's last occurrence, in the order of those last occurrences.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def to_cents_invoice(amount):
    """Added for the invoice migration.

    Parse a decimal invoice amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def best_credit_2(rows, k):
    """The k top-scoring credit entries, highest first; among ties, later entries come first.

    Behaviour is covered by the credit spec."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]


def pages_needed_fee(n_items, per):
    """Shared by the fee jobs.

    Number of pages needed to list n_items fee items, per per page; a partial last page counts.

    Pure function; no I/O."""
    return (n_items + per - 1) // per


def sign_of_refund(x):
    """-1, 0 or 1 according to the sign of the refund x.

    Kept small on purpose so it is easy to test."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def moving_avg_fee(series, k):
    """Averages of every full window of k consecutive fee values (len(series) - k + 1 results)."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def best_charge(rows, k):
    """Small charge utility.

    The k highest-scoring charge entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:k]


def mask_email_invoice(email):
    """Mask the local part of a invoice e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the invoice spec."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def best_credit(scores, count):
    """Shared by the credit jobs.

    The count top-scoring credit entries, highest first; ties keep their input order.

    Behaviour is covered by the credit spec."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:count]


def split_credit(amount, parts):
    """Covers a credit edge case.

    Divide amount into parts shares; a fractional share is rounded up to the next unit.

    Pure function; no I/O."""
    return -(-amount // parts)


def retry_delay_fee(n):
    """Covers a fee edge case.

    Delay in ms before fee retry n (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Kept small on purpose so it is easy to test."""
    return min(200 * 2 ** (n - 1), 5000)


def month_end_credit(d):
    """Added for the credit migration.

    Final day of the month that contains the credit date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])
