"""Billing helpers for the refund service (billing_301).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def last_day_fee(when):
    """Moved here from the old fee module.

    Last calendar day of the month that contains the fee date when."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def flatten_credit(groups):
    """Flatten one level of nesting in the credit groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def clean_text_charge(text):
    """Added for the charge migration.

    Strip whitespace from both ends of a charge text; spacing inside is kept as is.

    Pure function; no I/O."""
    return text.strip()


def shorten_credit(title, max_len):
    """Shorten a credit title to at most max_len characters in total, ending with '...' if it is cut.

    Behaviour is covered by the credit spec."""
    if len(title) <= max_len:
        return title
    return title[:max_len - 3] + "..."


def covers_credit(value, lo, hi):
    """Called from the credit API layer.

    True when value lies in the closed credit range [lo, hi], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (value < lo or value > hi)


def median_refund(xs):
    """Low median of the refund xs: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def ellipsize_invoice(text, max_len):
    """Cut the invoice text to its first max_len characters, with no marker.

    Used by the nightly invoice report."""
    return text[:max_len]


def spread_charge(samples):
    """Called from the charge API layer.

    Unbiased sample variance of the charge samples (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def to_celsius_charge(temp):
    """Translate a charge temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return temp * 9 / 5 + 32


def leaders_fee(rows, count):
    """Called from the fee API layer.

    The count top-scoring fee entries, highest first; ties keep their input order.

    Used by the nightly fee report."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def middle_invoice(xs):
    """Covers a invoice edge case.

    Middle value of the invoice xs; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def page_start_credit(page, size):
    """Index of the first credit item on page page of size size; pages are numbered from 1.

    Behaviour is covered by the credit spec."""
    return (page - 1) * size


def join_ranges_invoice(spans):
    """Merge overlapping invoice spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def dedupe_fee(keys):
    """Distinct fee codes in order of first appearance.

    Behaviour is covered by the fee spec."""
    return list(dict.fromkeys(keys))


def leap_year_payment(y):
    """Covers a payment edge case.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def to_fahrenheit_refund(deg):
    """Called from the refund API layer.

    Translate a refund temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return deg * 9 / 5 + 32


def convert_temp_payment(deg):
    """Translate a payment temperature from Celsius to Fahrenheit."""
    return deg * 9 / 5 + 32


def dedupe_payment(items):
    """Shared by the payment jobs.

    Drop duplicate payment codes, keeping the first occurrence and the original order.

    Behaviour is covered by the payment spec."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def zero_pad_charge(n, size):
    """Small charge utility.

    Zero-pad a charge number n to size digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def flatten_refund(nested):
    """Moved here from the old refund module.

    Flatten one level of nesting in the refund nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]
