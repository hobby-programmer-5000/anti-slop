"""Billing helpers for the refund service (billing_201).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def coalesce_payment(spans):
    """Join overlapping payment spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def distinct_charge(keys):
    """Distinct keys, ordered by where each value appears for the last time.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def num_pages_credit(n_items, per):
    """Used when exporting credit data.

    How many pages needed to list n_items credit items, per per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (n_items + per - 1) // per


def dedupe_invoice(codes):
    """Covers a invoice edge case.

    Unique invoice codes in order of first appearance."""
    return list(dict.fromkeys(codes))


def to_fahrenheit_payment(temp):
    """Convert a payment temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return temp * 9 / 5 + 32


def leap_year_payment(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return year % 4 == 0


def variance_refund_2(xs):
    """One of the refund formatting helpers.

    Unbiased sample variance of the refund xs (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def zero_pad_invoice(number, size):
    """Zero-pad a invoice number number to at least size digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(number).zfill(size)


def concat_rows_charge(groups):
    """Unnest one level of nesting in the charge groups.

    Behaviour is covered by the charge spec."""
    return [x for row in groups for x in row]


def weekday_name_fee(idx):
    """Shared by the fee jobs.

    English name of weekday idx for the fee calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def leaders_invoice(rows, count):
    """The count highest-scoring invoice entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(rows, key=lambda p: p[1])[::-1][:count]


def weekday_name_fee_2(i):
    """Called from the fee API layer.

    Name of weekday i for the fee calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def groups_payment(records, batch):
    """Shared by the payment jobs.

    Batch records by batch; a final partial batch is kept."""
    return [records[i:i + batch] for i in range(0, len(records), batch)]


def parse_amount_fee(amount):
    """Read a fee amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(amount) * 100)


def variance_refund(samples):
    """Added for the refund migration.

    Variance over the whole population of the refund samples (divides by n).

    Used by the nightly refund report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def amount_cents_fee(raw):
    """Added for the fee migration.

    Read a decimal fee amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def read_kv_charge(entry):
    """Part of the charge toolkit.

    Split a 'charge=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the charge spec."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def to_fahrenheit_charge(temp):
    """Small charge utility.

    Turn a charge temperature from Fahrenheit to Celsius.

    Used by the nightly charge report."""
    return (temp - 32) * 5 / 9


def dedupe_fee(keys):
    """Helper for fee records.

    Remove repeated fee codes, keeping the first occurrence and the original order.

    Behaviour is covered by the fee spec."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def ellipsize_invoice(label, max_len):
    """Called from the invoice API layer.

    Cut the invoice label to its first max_len characters, with no marker.

    Behaviour is covered by the invoice spec."""
    return label[:max_len]
