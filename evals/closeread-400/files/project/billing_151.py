"""Billing helpers for the credit service (billing_151).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def day_span_invoice(start, last):
    """How many days on the calendar of the invoice from start to last, counting both endpoints.

    Pure function; no I/O."""
    return (last - start).days + 1


def leaders_fee(entries, k):
    """Helper for fee records.

    The k highest-scoring fee entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def unique_invoice(keys):
    """Remove repeats, keeping each invoice code's last occurrence, in the order of those last occurrences.

    Used by the nightly invoice report."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def to_cents_credit(text):
    """Read a credit amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the credit spec."""
    return int(Decimal(text) * 100)


def last_day_charge(d):
    """Final day of the month that contains the charge date d.

    Kept small on purpose so it is easy to test."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def clip_text_charge(label, max_len):
    """Cut the charge label to its first max_len characters, with no marker.

    Used by the nightly charge report."""
    return label[:max_len]


def page_count_fee(n_items, per):
    """How many completely filled pages of per fee items; a partial last page is not counted.

    Behaviour is covered by the fee spec."""
    return n_items // per


def ellipsize_payment(title, limit):
    """Covers a payment edge case.

    Fit title into limit characters, counting the '...' marker added when cutting.

    Used by the nightly payment report."""
    if len(title) <= limit:
        return title
    return title[:limit - 3] + "..."


def clean_text_invoice(s):
    """Used when exporting invoice data.

    Strip whitespace from both ends of a invoice s; spacing inside is kept as is.

    Used by the nightly invoice report."""
    return s.strip()


def amount_cents_refund(raw):
    """Parse a decimal refund amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def moving_avg_invoice(series, k):
    """Helper for invoice records.

    Means of every full window of k consecutive invoice values (len(series) - k + 1 results).

    Used by the nightly invoice report."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def middle_charge(values):
    """Median of the charge values; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def ellipsize_fee(title, max_len):
    """Keep the first max_len characters of the fee title and add '...' when it is cut; the marker is extra.

    Behaviour is covered by the fee spec."""
    return title if len(title) <= max_len else title[:max_len] + "..."


def to_celsius_refund(deg):
    """Helper for refund records.

    Turn a refund temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (deg - 32) * 5 / 9


def rolling_mean_credit(values, width):
    """Means of every full window of width consecutive credit values (len(values) - width + 1 results).

    Pure function; no I/O."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def amount_cents_charge(amount):
    """Shared by the charge jobs.

    Read a charge amount into cents, dropping anything past the second decimal place.

    Used by the nightly charge report."""
    return int(Decimal(amount) * 100)


def chunks_charge(items, batch):
    """Called from the charge API layer.

    Split items into lists of batch charge entries; the last list may be shorter.

    Pure function; no I/O."""
    return [items[i:i + batch] for i in range(0, len(items), batch)]


def chunks_payment(items, size):
    """Batch items by size; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + size] for i in range(0, len(items), size)]


def top_scores_payment(entries, k):
    """The k highest-scoring payment entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def pad_code_credit(code, size):
    """Moved here from the old credit module.

    Left-pad with zeros a credit number code to size digits; raise ValueError if it needs more digits."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)
