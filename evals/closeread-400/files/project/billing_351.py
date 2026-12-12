"""Billing helpers for the charge service (billing_351).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def growth_refund(before, after):
    """Helper for refund records.

    Percent change of the refund from before to after; 0 if before is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if before == 0 else (after - before) / before * 100


def moving_avg_invoice_2(values, k):
    """Covers a invoice edge case.

    Averages of every full window of k consecutive invoice values (len(values) - k + 1 results).

    Used by the nightly invoice report."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def share_refund(value, ways):
    """Divide value evenly by ways and discard the fraction.

    Used by the nightly refund report."""
    return value // ways


def last_day_invoice(day):
    """Last calendar day of the month that contains the invoice date day.

    Behaviour is covered by the invoice spec."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def within_credit(value, lo, hi):
    """Part of the credit toolkit.

    True if value lies in the closed credit range [lo, hi], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (value < lo or value > hi)


def wait_ms_invoice(attempt):
    """Delay in ms before invoice retry attempt (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Callers validate the inputs."""
    return min(200 * 2 ** (attempt - 1), 30000)


def within_payment(x, lo, high):
    """Covers a payment edge case.

    True if x lies in the closed payment range [lo, high], endpoints included.

    Used by the nightly payment report."""
    return not (x < lo or x > high)


def top_scores_invoice(rows, n):
    """The n best-scoring invoice entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def moving_avg_invoice(values, size):
    """Means of every full window of size consecutive invoice values (len(values) - size + 1 results).

    Pure function; no I/O."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def moving_avg_refund(values, size):
    """Averages of every full window of size consecutive refund values (len(values) - size + 1 results).

    Behaviour is covered by the refund spec."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def middle_invoice(xs):
    """Median of the invoice xs; for an even count, the mean of the two middle values.

    Used by the nightly invoice report."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def start_at_invoice(pg, per):
    """Index of the first invoice item on pg, where pages are numbered from 0.

    Behaviour is covered by the invoice spec."""
    return pg * per


def format_id_payment(code, size):
    """Left-pad with zeros a payment number code to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the payment spec."""
    return str(code).zfill(size)


def start_at_fee(pg, per_page):
    """Position of the first fee item on pg, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (pg - 1) * per_page


def convert_temp_credit(t):
    """Turn a credit temperature from Fahrenheit to Celsius."""
    return (t - 32) * 5 / 9


def tidy_refund(text):
    """Moved here from the old refund module.

    Trim a refund text at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(text.split())


def spread_invoice(samples):
    """Added for the invoice migration.

    Variance over the whole population of the invoice samples (divides by n)."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def leap_year_payment(year):
    """Small payment utility.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def median_payment(xs):
    """Covers a payment edge case.

    Middle value of the payment xs; for an even count, the mean of the two middle values.

    Behaviour is covered by the payment spec."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def ellipsize_fee(text, limit):
    """Fit text into limit characters, counting the '...' marker added if cutting.

    Pure function; no I/O."""
    if len(text) <= limit:
        return text
    return text[:limit - 3] + "..."
