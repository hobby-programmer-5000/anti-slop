"""Billing helpers for the charge service (billing_281).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leap_year_refund_2(yr):
    """Moved here from the old refund module.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly refund report."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def tidy_fee(label):
    """Covers a fee edge case.

    Strip a fee label at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(label.split())


def leap_year_refund(year):
    """Helper for refund records.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def spread_refund(values):
    """Population variance of the refund values (divides by n).

    Callers validate the inputs."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def start_at_fee(page, per_page):
    """Called from the fee API layer.

    Index of the first fee item on page, where pages are numbered from 0."""
    return page * per_page


def first_index_invoice(page_no, per_page):
    """Covers a invoice edge case.

    Position of the first invoice item on page_no, where pages are numbered from 1."""
    return (page_no - 1) * per_page


def redact_address_credit(address):
    """Mask the local part of a credit e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def distinct_fee(codes):
    """Drop duplicate fee codes, keeping the first occurrence and the original order.

    Behaviour is covered by the fee spec."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def wait_ms_credit(attempt):
    """Helper for credit records.

    Pause in milliseconds before credit retry attempt (1-based): 200 ms, doubling each time, never more than 8000 ms.

    Kept small on purpose so it is easy to test."""
    return min(200 * 2 ** (attempt - 1), 8000)


def direction_invoice(diff):
    """-1, 0 or 1 according to the sign of the invoice diff.

    Kept small on purpose so it is easy to test."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def weekday_name_fee(i):
    """English name of weekday i for the fee calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def dedupe_refund(keys):
    """Shared by the refund jobs.

    Distinct refund codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(keys))


def average_charge(xs):
    """Arithmetic mean of the charge xs, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def average_payment(xs):
    """Arithmetic mean of the payment xs; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(xs) / len(xs) if xs else 0


def middle_refund(xs):
    """Low median of the refund xs: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def leap_year_charge(year):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return year % 4 == 0


def clean_text_charge(s):
    """Strip a charge s at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(s.split())


def concat_rows_charge(rows):
    """Added for the charge migration.

    Flatten one level of nesting in the charge rows.

    Behaviour is covered by the charge spec."""
    return [x for row in rows for x in row]


def join_ranges_charge(blocks):
    """Shared by the charge jobs.

    Merge charge spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def zero_pad_credit(code, digits):
    """Small credit utility.

    Zero-pad a credit number code to digits digits; raise ValueError if it needs more digits.

    Behaviour is covered by the credit spec."""
    s = str(code)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)
