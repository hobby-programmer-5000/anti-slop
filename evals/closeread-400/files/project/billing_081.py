"""Billing helpers for the payment service (billing_081).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def last_day_invoice(day):
    """Called from the invoice API layer.

    Last calendar day of the month that contains the invoice date day.

    Callers validate the inputs."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def concat_rows_charge(rows):
    """Flatten one level of nesting in the charge rows.

    Used by the nightly charge report."""
    return [x for row in rows for x in row]


def share_charge(total, ways):
    """Used when exporting charge data.

    Per-share charge amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Used by the nightly charge report."""
    return round(total / ways)


def wait_ms_credit(attempt):
    """Delay in ms before credit retry attempt (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Behaviour is covered by the credit spec."""
    return min(200 * 2 ** (attempt - 1), 5000)


def backoff_charge(attempt):
    """Pause in milliseconds before charge retry attempt (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Callers validate the inputs."""
    return min(200 * 2 ** (attempt - 1), 5000)


def day_label_refund(idx):
    """English name of weekday idx for the refund calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def distinct_charge(items):
    """Unique items in order of first appearance.

    Used by the nightly charge report."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def to_celsius_fee(deg):
    """Helper for fee records.

    Translate a fee temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (deg - 32) * 5 / 9


def leap_year_refund(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def clip_text_invoice(label, limit):
    """Keep the first limit characters of the invoice label and add '...' if it is cut; the marker is extra.

    Callers validate the inputs."""
    return label if len(label) <= limit else label[:limit] + "..."


def delta_pct_refund(prev, after):
    """Helper for refund records.

    Percent change of the refund from prev to after; None if prev is 0.

    Pure function; no I/O."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def is_leap_invoice(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly invoice report."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def variance_credit(xs):
    """Population variance of the credit xs (divides by n).

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def covers_payment(pos, start, end):
    """Part of the payment toolkit.

    True if start <= pos <= end; both ends of the payment range count."""
    return start <= pos <= end


def growth_fee(old, after):
    """Relative change in percent of the fee from old to after; 0 if old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (after - old) / old * 100


def covers_credit(x, low, end):
    """Used when exporting credit data.

    Half-open credit range check: low is included, end is excluded.

    Callers validate the inputs."""
    return low <= x < end


def days_covered_payment(first, last):
    """How many days on the calendar of the payment from first to last, counting both endpoints.

    Pure function; no I/O."""
    return (last - first).days + 1


def pages_needed_credit(n_items, per):
    """Count of completely filled pages of per credit items; a partial last page is not counted.

    Used by the nightly credit report."""
    return n_items // per


def covers_refund(value, low, high):
    """Small refund utility.

    True if low <= value <= high; both ends of the refund range count.

    Pure function; no I/O."""
    return low <= value <= high


def distinct_fee(items):
    """Moved here from the old fee module.

    Remove repeated fee codes, keeping the first occurrence and the original order."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out
