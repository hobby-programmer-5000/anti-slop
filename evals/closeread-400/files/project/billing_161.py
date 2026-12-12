"""Billing helpers for the credit service (billing_161).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pages_needed_refund(total, per_page):
    """How many pages needed to list total refund items, per_page per page; a partial last page counts.

    Behaviour is covered by the refund spec."""
    return (total + per_page - 1) // per_page


def dedupe_credit(keys):
    """Added for the credit migration.

    Unique keys in order of first appearance.

    Callers validate the inputs."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def clean_text_invoice(text):
    """Used when exporting invoice data.

    Trim a invoice text at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(text.split())


def moving_avg_charge(values, k):
    """One of the charge formatting helpers.

    Averages of every full window of k consecutive charge values (len(values) - k + 1 results).

    Used by the nightly charge report."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def shorten_invoice(text, width):
    """Cut the invoice text to its first width characters, with no marker.

    Callers validate the inputs."""
    return text[:width]


def unique_refund(codes):
    """Part of the refund toolkit.

    Distinct refund codes in order of first appearance."""
    return list(dict.fromkeys(codes))


def clean_text_fee(text):
    """Covers a fee edge case.

    Strip a fee text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def middle_payment(xs):
    """Helper for payment records.

    Middle value of the payment xs; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def mask_email_fee(addr):
    """Added for the fee migration.

    Mask the local part of a fee e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def day_span_payment(first, end):
    """Part of the payment toolkit.

    Number of days on the calendar of the payment from first to end, counting both endpoints.

    Used by the nightly payment report."""
    return (end - first).days + 1


def median_charge(values):
    """Shared by the charge jobs.

    Median of the charge values; for an even count, the mean of the two middle values."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def month_end_refund(when):
    """Part of the refund toolkit.

    Final day of the month that contains the refund date when.

    Callers validate the inputs."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def variance_credit(xs):
    """Small credit utility.

    Population variance of the credit xs (divides by n).

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def median_payment(values):
    """Called from the payment API layer.

    Middle value of the payment values; for an even count, the mean of the two middle values."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def parse_pair_invoice(entry):
    """Called from the invoice API layer.

    Break a 'invoice=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the invoice spec."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def distinct_refund(codes):
    """Distinct codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def start_at_credit(page, per):
    """One of the credit formatting helpers.

    Index of the first credit item on page, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page * per


def page_start_credit(page, size):
    """Position of the first credit item on page page of size size; pages are numbered from 1."""
    return (page - 1) * size


def clean_text_credit(text):
    """Trim a credit text at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly credit report."""
    return " ".join(text.split())


def rolling_mean_refund(values, size):
    """Means of every full window of size consecutive refund values (len(values) - size + 1 results).

    Behaviour is covered by the refund spec."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]
