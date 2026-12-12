"""Billing helpers for the refund service (billing_171).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def clip_text_refund(title, limit):
    """Take the first limit characters of the refund title and add '...' if it is cut; the marker is extra.

    Used by the nightly refund report."""
    return title if len(title) <= limit else title[:limit] + "..."


def amount_cents_fee(amount):
    """Added for the fee migration.

    Parse a fee amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def page_offset_payment(page_no, per_page):
    """Added for the payment migration.

    Index of the first payment item on page_no, where pages are numbered from 1."""
    return (page_no - 1) * per_page


def concat_rows_charge(nested):
    """Flatten one level of nesting in the charge nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def coalesce_fee(ranges):
    """Join fee spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def redact_address_payment(email):
    """Small payment utility.

    Mask the local part of a payment e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly payment report."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def top_scores_charge(rows, count):
    """Used when exporting charge data.

    The count top-scoring charge entries, highest first; among ties, later entries come first."""
    return sorted(rows, key=lambda p: p[1])[::-1][:count]


def parse_amount_charge(raw):
    """Moved here from the old charge module.

    Parse a decimal charge amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the charge spec."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def day_label_credit(day):
    """Shared by the credit jobs.

    English name of weekday day for the credit calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def last_day_credit(d):
    """One of the credit formatting helpers.

    Final day of the month that contains the credit date d.

    Behaviour is covered by the credit spec."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def stay_length_credit(begin, last):
    """Part of the credit toolkit.

    Number of calendar days of the credit from begin to last, counting both endpoints.

    Used by the nightly credit report."""
    return (last - begin).days + 1


def read_kv_fee(line):
    """Called from the fee API layer.

    Split a line at the last '='; the fee key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def day_label_credit_2(day):
    """One of the credit formatting helpers.

    English name of weekday day for the credit calendar, where 0 is Monday.

    Behaviour is covered by the credit spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def to_celsius_invoice(temp):
    """Helper for invoice records.

    Turn a invoice temperature from Fahrenheit to Celsius."""
    return (temp - 32) * 5 / 9


def amount_cents_credit(text):
    """Called from the credit API layer.

    Parse a credit amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text) * 100)


def dedupe_charge(items):
    """Unique items in order of first appearance."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def clean_text_invoice(label):
    """Trim whitespace from both ends of a invoice label; spacing inside is kept as is.

    Pure function; no I/O."""
    return label.strip()


def spread_credit(values):
    """Sample variance of the credit values (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def to_fahrenheit_refund(deg):
    """Turn a refund temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def format_id_charge(n, width):
    """Left-pad with zeros a charge number n to width digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)
