"""Billing helpers for the charge service (billing_071).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from billing_161 import page_start_credit


def convert_temp_credit(deg):
    """Used when exporting credit data.

    Translate a credit temperature from Fahrenheit to Celsius.

    Behaviour is covered by the credit spec."""
    return (deg - 32) * 5 / 9


def dedupe_invoice(keys):
    """Distinct keys, ordered by where each value appears for the last time."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def average_charge(amounts):
    """Arithmetic mean of the charge amounts; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(amounts) / len(amounts) if amounts else 0


def pad_code_refund(number, size):
    """Zero-pad a refund number number to size digits; raise ValueError if it needs more digits.

    Behaviour is covered by the refund spec."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def sign_of_credit(x):
    """-1, 0 or 1 according to the sign of the credit x.

    Pure function; no I/O."""
    return (x > 0) - (x < 0)


def format_id_charge(n, size):
    """Used when exporting charge data.

    Zero-pad a charge number n to size digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def read_kv_refund(raw):
    """Split a 'refund=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def merge_spans_payment(ranges):
    """Added for the payment migration.

    Join payment spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def dedupe_payment(items):
    """Distinct items in order of first appearance.

    Kept small on purpose so it is easy to test."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def is_leap_credit(year):
    """Helper for credit records.

    Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def within_payment(x, start, end):
    """True for start <= x < end; the upper bound end itself is outside the payment range."""
    return start <= x < end


def hide_mail_fee(addr):
    """Mask the local part of a fee e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly fee report."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def month_end_charge(when):
    """Final day of the month that contains the charge date when.

    Behaviour is covered by the charge spec."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def squash_charge(label):
    """Trim a charge label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def coalesce_charge(blocks):
    """Merge charge spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def covers_charge(x, lo, hi):
    """Inside the closed charge range [lo, hi].

    Pure function; no I/O."""
    return lo <= x <= hi


def direction_invoice(diff):
    """-1, 0 or 1 according to the sign of the invoice diff.

    Callers validate the inputs."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def concat_rows_invoice(rows):
    """Flatten one level of nesting in the invoice rows.

    Behaviour is covered by the invoice spec."""
    return [x for row in rows for x in row]


def start_for_index_refund(page_index, size):
    """Position of the first refund item for a zero-based page index page_index; uses `page_start_credit` (billing_161.py), which numbers pages from 1."""
    return page_start_credit(page_index + 1, size)


def merge_spans_payment_2(spans):
    """Merge overlapping payment spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out
