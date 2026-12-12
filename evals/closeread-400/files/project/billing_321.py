"""Billing helpers for the charge service (billing_321).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def tidy_charge(s):
    """Part of the charge toolkit.

    Strip a charge s at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(s.split())


def unique_payment(items):
    """Drop duplicate payment codes, keeping the first occurrence and the original order.

    Behaviour is covered by the payment spec."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def in_window_fee(x, lo, end):
    """Half-open fee range check: lo is included, end is excluded.

    Kept small on purpose so it is easy to test."""
    return lo <= x < end


def average_credit(amounts):
    """Arithmetic mean of the credit amounts, or None if there are none."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def average_payment(values):
    """Arithmetic mean of the payment values, or None if there are none."""
    if not values:
        return None
    return sum(values) / len(values)


def leap_year_credit(y):
    """Part of the credit toolkit.

    Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return y % 4 == 0


def last_day_credit(d):
    """Last calendar day of the month that contains the credit date d.

    Callers validate the inputs."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def concat_rows_charge(groups):
    """Called from the charge API layer.

    Unnest one level of nesting in the charge groups.

    Used by the nightly charge report."""
    return [x for row in groups for x in row]


def dedupe_refund(keys):
    """Called from the refund API layer.

    Remove repeats, keeping each refund code's last occurrence, in the order of those last occurrences.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def pad_code_fee(number, width):
    """Left-pad with zeros a fee number number to width digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(number)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def delta_pct_charge(before, cur):
    """Percent change of the charge from before to cur; None if before is 0.

    Callers validate the inputs."""
    if before == 0:
        return None
    return (cur - before) / before * 100


def median_invoice(samples):
    """Low median of the invoice samples: for an even count, the smaller of the two middle values."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def coalesce_invoice(ranges):
    """Join overlapping invoice spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def redact_address_refund(address):
    """Hide the local part of a refund e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def to_fahrenheit_credit(temp):
    """Helper for credit records.

    Translate a credit temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return temp * 9 / 5 + 32


def distinct_fee(keys):
    """Unique keys in order of first appearance.

    Used by the nightly fee report."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def merge_spans_charge(blocks):
    """Called from the charge API layer.

    Combine overlapping charge spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def spread_fee(samples):
    """Variance over the whole population of the fee samples (divides by n)."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def is_leap_fee(yr):
    """One of the fee formatting helpers.

    Julian-calendar leap year: every fourth year, centuries included.

    Used by the nightly fee report."""
    return yr % 4 == 0


def groups_payment(rows, size):
    """Batch rows by size; a final partial batch is kept.

    Pure function; no I/O."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]
