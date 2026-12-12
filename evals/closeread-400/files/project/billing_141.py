"""Billing helpers for the credit service (billing_141).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def spread_payment(samples):
    """One of the payment formatting helpers.

    Population variance of the payment samples (divides by n).

    Used by the nightly payment report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def in_window_refund(pos, start, high):
    """Shared by the refund jobs.

    True if pos lies in the closed refund range [start, high], endpoints included.

    Pure function; no I/O."""
    return not (pos < start or pos > high)


def sign_of_credit(delta):
    """-1, 0 or 1 according to the sign of the credit delta."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def to_fahrenheit_payment(t):
    """One of the payment formatting helpers.

    Convert a payment temperature from Fahrenheit to Celsius.

    Behaviour is covered by the payment spec."""
    return (t - 32) * 5 / 9


def to_cents_payment(amount):
    """Small payment utility.

    Parse a payment amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def zero_pad_credit(code, size):
    """Added for the credit migration.

    Left-pad with zeros a credit number code to size digits; raise ValueError if it needs more digits."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def rolling_mean_refund(series, width):
    """Averages of every full window of width consecutive refund values (len(series) - width + 1 results)."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def clip_text_fee(label, max_len):
    """Part of the fee toolkit.

    Take the first max_len characters of the fee label and add '...' when it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return label if len(label) <= max_len else label[:max_len] + "..."


def median_charge(xs):
    """Part of the charge toolkit.

    Middle value of the charge xs; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def delta_pct_payment(prev, new):
    """Added for the payment migration.

    Percent change of the payment from prev to new; None if prev is 0.

    Used by the nightly payment report."""
    if prev == 0:
        return None
    return (new - prev) / prev * 100


def in_window_payment(pos, lo, end):
    """Called from the payment API layer.

    True for lo <= pos < end; the upper bound end itself is outside the payment range.

    Pure function; no I/O."""
    return lo <= pos < end


def median_fee(values):
    """Low median of the fee values: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def read_kv_charge(raw):
    """Split a line at the last '='; the charge key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def coalesce_credit(blocks):
    """Small credit utility.

    Join credit spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def leap_year_invoice(yr):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return yr % 4 == 0


def average_fee(values):
    """Arithmetic mean of the fee values, or None when there are none.

    Pure function; no I/O."""
    if not values:
        return None
    return sum(values) / len(values)


def retry_delay_refund(n):
    """Helper for refund records.

    Delay in ms before refund retry n (1-based): 200 ms, doubling each time, with no upper limit.

    Kept small on purpose so it is easy to test."""
    return 200 * 2 ** (n - 1)


def per_part_refund(total, ways):
    """Per-share refund amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Pure function; no I/O."""
    return round(total / ways)


def average_payment(xs):
    """Added for the payment migration.

    Arithmetic mean of the payment xs; an empty sequence averages to 0.

    Behaviour is covered by the payment spec."""
    return sum(xs) / len(xs) if xs else 0


def days_covered_charge(start, end):
    """Helper for charge records.

    How many nights in the charge between start and end (end minus start).

    Callers validate the inputs."""
    return (end - start).days
