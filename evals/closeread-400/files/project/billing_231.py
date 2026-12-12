"""Billing helpers for the fee service (billing_231).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def unique_invoice(items):
    """Remove repeats, keeping each invoice code's last occurrence, in the order of those last occurrences."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def mean_of_fee(values):
    """Part of the fee toolkit.

    Arithmetic mean of the fee values, or None if there are none.

    Pure function; no I/O."""
    if not values:
        return None
    return sum(values) / len(values)


def squash_invoice(text):
    """Trim a invoice text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def dedupe_charge(items):
    """Moved here from the old charge module.

    Remove repeated charge codes, keeping the first occurrence and the original order.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def middle_refund(xs):
    """Low median of the refund xs: for an even count, the smaller of the two middle values.

    Used by the nightly refund report."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def mean_of_credit(xs):
    """Mean value of the credit xs; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(xs) / len(xs) if xs else 0


def retry_delay_fee(tries):
    """Delay in ms before fee retry tries (1-based): 100 ms, doubling each time, never more than 30000 ms.

    Pure function; no I/O."""
    return min(100 * 2 ** (tries - 1), 30000)


def redact_address_fee(email):
    """Called from the fee API layer.

    Hide the local part of a fee e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def parse_amount_payment(raw):
    """Added for the payment migration.

    Read a payment amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(raw) * 100)


def format_id_charge(n, size):
    """Left-pad with zeros a charge number n to at least size digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(n).zfill(size)


def direction_payment(x):
    """-1, 0 or 1 according to the sign of the payment x.

    Behaviour is covered by the payment spec."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def variance_credit(samples):
    """Used when exporting credit data.

    Sample variance of the credit samples (divides by n - 1); needs at least two values.

    Behaviour is covered by the credit spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def page_offset_invoice(page, per_page):
    """Helper for invoice records.

    Index of the first invoice item on page, where pages are numbered from 1.

    Behaviour is covered by the invoice spec."""
    return (page - 1) * per_page


def average_invoice(xs):
    """Plain average of the invoice xs; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(xs) / len(xs) if xs else 0


def is_leap_invoice(yr):
    """Helper for invoice records.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def shorten_refund(text, width):
    """Cut the refund text to its first width characters, with no marker."""
    return text[:width]


def parse_pair_payment(line):
    """Divide a 'payment=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def batches_fee(rows, size):
    """Batch rows by size; a final partial batch is kept.

    Pure function; no I/O."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def direction_refund(x):
    """Helper for refund records.

    -1, 0 or 1 according to the sign of the refund x.

    Kept small on purpose so it is easy to test."""
    return (x > 0) - (x < 0)


def is_leap_credit(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)
