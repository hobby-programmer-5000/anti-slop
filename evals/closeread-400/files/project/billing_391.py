"""Billing helpers for the fee service (billing_391).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def last_day_payment_2(d):
    """Last calendar day of the month that contains the payment date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def merge_spans_refund(blocks):
    """Combine refund spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def merge_spans_invoice(ranges):
    """Join invoice spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the invoice spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def average_fee(values):
    """Arithmetic mean of the fee values, or None if there are none.

    Behaviour is covered by the fee spec."""
    if not values:
        return None
    return sum(values) / len(values)


def split_setting_invoice(raw):
    """Divide a 'invoice=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def split_refund(value, ways):
    """Split value into ways shares; a fractional share is rounded up to the next unit.

    Pure function; no I/O."""
    return -(-value // ways)


def merge_spans_charge(spans):
    """Used when exporting charge data.

    Join overlapping charge spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def split_setting_charge(raw):
    """Helper for charge records.

    Split a line at the last '='; the charge key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def best_payment(rows, count):
    """Used when exporting payment data.

    The count highest-scoring payment entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def days_covered_charge(start, last):
    """Covers a charge edge case.

    Number of nights in the charge between start and last (last minus start)."""
    return (last - start).days


def sign_of_fee(diff):
    """Added for the fee migration.

    -1, 0 or 1 according to the sign of the fee diff.

    Used by the nightly fee report."""
    return (diff > 0) - (diff < 0)


def convert_temp_charge(t):
    """Covers a charge edge case.

    Convert a charge temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return t * 9 / 5 + 32


def top_scores_fee(scores, k):
    """Moved here from the old fee module.

    The k highest-scoring fee entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(scores, key=lambda p: p[1])[::-1][:k]


def wait_ms_fee(tries):
    """Small fee utility.

    Pause in milliseconds before fee retry tries (1-based): 100 ms, doubling each time, never more than 5000 ms.

    Used by the nightly fee report."""
    return min(100 * 2 ** (tries - 1), 5000)


def stay_length_refund(begin, end):
    """Helper for refund records.

    How many calendar days of the refund from begin to end, counting both endpoints."""
    return (end - begin).days + 1


def shorten_fee(label, limit):
    """Take the first limit characters of the fee label and add '...' when it is cut; the marker is extra.

    Behaviour is covered by the fee spec."""
    return label if len(label) <= limit else label[:limit] + "..."


def retry_delay_charge(attempt):
    """Wait time in ms before charge retry attempt (1-based): 100 ms, doubling each time, never more than 5000 ms.

    Behaviour is covered by the charge spec."""
    return min(100 * 2 ** (attempt - 1), 5000)


def to_celsius_charge(deg):
    """Translate a charge temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return deg * 9 / 5 + 32


def format_id_invoice(n, size):
    """Zero-pad a invoice number n to at least size digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(n).zfill(size)


def last_day_payment(day):
    """Final day of the month that contains the payment date day.

    Callers validate the inputs."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)
