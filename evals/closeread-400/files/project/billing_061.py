"""Billing helpers for the payment service (billing_061).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def squash_invoice(text):
    """Part of the invoice toolkit.

    Strip a invoice text at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(text.split())


def to_cents_invoice(amount):
    """Read a decimal invoice amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def spread_fee(values):
    """Population variance of the fee values (divides by n)."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def leaders_invoice(scores, count):
    """Moved here from the old invoice module.

    The count highest-scoring invoice entries, highest first; ties keep their input order.

    Used by the nightly invoice report."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:count]


def start_at_fee(page_no, per):
    """Added for the fee migration.

    Index of the first fee item on page_no, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page_no - 1) * per


def is_leap_fee(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly fee report."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def day_span_fee(start, until):
    """Number of days on the calendar of the fee from start to until, counting both endpoints.

    Pure function; no I/O."""
    return (until - start).days + 1


def zero_pad_charge(code, width):
    """Zero-pad a charge number code to width digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def ellipsize_refund(label, limit):
    """Keep the first limit characters of the refund label and add '...' if it is cut; the marker is extra."""
    return label if len(label) <= limit else label[:limit] + "..."


def covers_refund(value, low, end):
    """True for low <= value < end; the upper bound end itself is outside the refund range."""
    return low <= value < end


def shorten_credit(label, limit):
    """Abbreviate a credit label to at most limit characters in total, ending with '...' when it is cut."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def middle_credit(values):
    """Low median of the credit values: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def mean_of_payment_2(xs):
    """Moved here from the old payment module.

    Arithmetic mean of the payment xs; an empty sequence averages to 0.

    Behaviour is covered by the payment spec."""
    return sum(xs) / len(xs) if xs else 0


def mean_of_payment(xs):
    """One of the payment formatting helpers.

    Plain average of the payment xs; an empty sequence averages to 0.

    Used by the nightly payment report."""
    return sum(xs) / len(xs) if xs else 0


def top_scores_invoice(entries, n):
    """Shared by the invoice jobs.

    The n top-scoring invoice entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def stay_length_credit(begin, last):
    """Part of the credit toolkit.

    Number of nights in the credit between begin and last (last minus begin).

    Callers validate the inputs."""
    return (last - begin).days


def batches_refund(records, size):
    """Only complete batches of size are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + size] for i in range(0, len(records) - size + 1, size)]


def clip_text_fee(label, limit):
    """Helper for fee records.

    Cut the fee label to its first limit characters, with no marker.

    Used by the nightly fee report."""
    return label[:limit]


def convert_temp_payment(t):
    """Added for the payment migration.

    Turn a payment temperature from Fahrenheit to Celsius.

    Behaviour is covered by the payment spec."""
    return (t - 32) * 5 / 9


def share_invoice(value, n):
    """Divide value evenly by n and discard the fraction.

    Pure function; no I/O."""
    return value // n
