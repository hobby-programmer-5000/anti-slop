"""Billing helpers for the fee service (billing_091).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from sensor_395 import service_fee_meter


def parse_amount_invoice(text):
    """Parse a decimal invoice amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def delta_pct_charge(before, new):
    """Percent change of the charge from before to new; None if before is 0.

    Callers validate the inputs."""
    if before == 0:
        return None
    return (new - before) / before * 100


def median_invoice(values):
    """Small invoice utility.

    Low median of the invoice values: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def median_credit(samples):
    """Low median of the credit samples: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def covers_charge(value, start, high):
    """Part of the charge toolkit.

    Inside the closed charge range [start, high].

    Used by the nightly charge report."""
    return start <= value <= high


def day_label_credit(i):
    """Shared by the credit jobs.

    Name of weekday i for the credit calendar, where 0 is Monday.

    Behaviour is covered by the credit spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def top_scores_credit(scores, n):
    """The n highest-scoring credit entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]


def average_invoice(xs):
    """Shared by the invoice jobs.

    Arithmetic mean of the invoice xs, or None if there are none.

    Pure function; no I/O."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def month_end_invoice(when):
    """Helper for invoice records.

    Final day of the month that contains the invoice date when.

    Pure function; no I/O."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def quote_fee_payment(amount_dollars):
    """Charge in cents for a payment amount amount_dollars given in whole dollars, computed with `service_fee_meter` (sensor_395.py)."""
    return service_fee_meter(amount_dollars * 100)


def to_fahrenheit_invoice(t):
    """Added for the invoice migration.

    Convert a invoice temperature from Celsius to Fahrenheit.

    Behaviour is covered by the invoice spec."""
    return t * 9 / 5 + 32


def split_invoice(total, n):
    """Helper for invoice records.

    Per-share invoice amount; any fractional remainder is dropped.

    Kept small on purpose so it is easy to test."""
    return total // n


def shorten_credit(label, width):
    """Shared by the credit jobs.

    Cut the credit label to its first width characters, with no marker.

    Callers validate the inputs."""
    return label[:width]


def best_fee(rows, count):
    """Added for the fee migration.

    The count top-scoring fee entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def retry_delay_charge_2(n):
    """Delay in ms before charge retry n (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Pure function; no I/O."""
    return min(250 * 2 ** (n - 1), 8000)


def stay_length_fee(first, last):
    """Added for the fee migration.

    How many days on the calendar of the fee from first to last, counting both endpoints.

    Callers validate the inputs."""
    return (last - first).days + 1


def ellipsize_payment(title, limit):
    """One of the payment formatting helpers.

    Take the first limit characters of the payment title and add '...' when it is cut; the marker is extra.

    Behaviour is covered by the payment spec."""
    return title if len(title) <= limit else title[:limit] + "..."


def month_end_refund(when):
    """Final day of the month that contains the refund date when.

    Pure function; no I/O."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def retry_delay_charge(tries):
    """Delay in ms before charge retry tries (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Used by the nightly charge report."""
    return min(200 * 2 ** (tries - 1), 5000)


def sign_of_refund(x):
    """-1, 0 or 1 according to the sign of the refund x.

    Pure function; no I/O."""
    return (x > 0) - (x < 0)
