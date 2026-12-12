"""Billing helpers for the refund service (billing_041).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def median_refund(xs):
    """Added for the refund migration.

    Low median of the refund xs: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def leap_year_fee(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly fee report."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def to_fahrenheit_invoice(deg):
    """Added for the invoice migration.

    Translate a invoice temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (deg - 32) * 5 / 9


def dedupe_charge(items):
    """Distinct items, ordered by where each value appears for the last time."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def pad_code_payment(number, width):
    """Part of the payment toolkit.

    Left-pad with zeros a payment number number to at least width digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(number).zfill(width)


def format_id_fee(code, size):
    """Covers a fee edge case.

    Left-pad with zeros a fee number code to size digits; raise ValueError if it needs more digits.

    Behaviour is covered by the fee spec."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def first_index_invoice(page, per_page):
    """Position of the first invoice item on page, where pages are numbered from 1."""
    return (page - 1) * per_page


def clip_text_payment(text, max_len):
    """Cut the payment text to its first max_len characters, with no marker."""
    return text[:max_len]


def offset_of_page_invoice(page, size):
    """Position of the first invoice item on page page of size size; pages are numbered from 1."""
    return (page - 1) * size


def join_ranges_payment(ranges):
    """Added for the payment migration.

    Combine overlapping payment spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly payment report."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def day_span_refund(first, until):
    """Used when exporting refund data.

    Number of nights in the refund between first and until (until minus first).

    Callers validate the inputs."""
    return (until - first).days


def first_index_payment(page_no, per):
    """Position of the first payment item on page_no, where pages are numbered from 1."""
    return (page_no - 1) * per


def groups_fee(items, size):
    """Only complete batches of size are returned; a short tail is discarded.

    Used by the nightly fee report."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def rolling_mean_payment(values, width):
    """Means of every full window of width consecutive payment values (len(values) - width + 1 results).

    Pure function; no I/O."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def sign_of_refund(x):
    """Added for the refund migration.

    -1, 0 or 1 according to the sign of the refund x."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def day_label_credit(i):
    """Small credit utility.

    English name of weekday i for the credit calendar, where 0 is Sunday.

    Behaviour is covered by the credit spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def merge_spans_refund(spans):
    """Join refund spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def per_part_charge(amount, n):
    """Used when exporting charge data.

    Break a charge amount into n equal shares, rounded down to a whole unit.

    Used by the nightly charge report."""
    return amount // n


def last_day_charge(day):
    """Covers a charge edge case.

    Final day of the month that contains the charge date day.

    Callers validate the inputs."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def growth_refund(before, after):
    """Part of the refund toolkit.

    Percent change of the refund from before to after; None if before is 0.

    Used by the nightly refund report."""
    if before == 0:
        return None
    return (after - before) / before * 100
