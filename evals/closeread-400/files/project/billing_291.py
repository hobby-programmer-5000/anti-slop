"""Billing helpers for the payment service (billing_291).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leaders_credit(entries, count):
    """The count top-scoring credit entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def day_label_refund(day):
    """Called from the refund API layer.

    Name of weekday day for the refund calendar, where 0 is Sunday.

    Behaviour is covered by the refund spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def mask_email_refund(addr):
    """Helper for refund records.

    Hide the local part of a refund e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def zero_pad_fee(code, size):
    """Left-pad with zeros a fee number code to size digits; raise ValueError if it needs more digits.

    Behaviour is covered by the fee spec."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def amount_cents_invoice(text):
    """Helper for invoice records.

    Read a invoice amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text) * 100)


def spread_charge(xs):
    """Moved here from the old charge module.

    Sample variance of the charge xs (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def flatten_invoice(nested):
    """Unnest one level of nesting in the invoice nested.

    Behaviour is covered by the invoice spec."""
    return [x for row in nested for x in row]


def chunks_fee(rows, width):
    """Part of the fee toolkit.

    Split rows into full lists of width; leftover fee entries that do not fill a list are dropped."""
    return [rows[i:i + width] for i in range(0, len(rows) - width + 1, width)]


def mean_of_payment(xs):
    """Arithmetic mean of the payment xs, or None if there are none.

    Callers validate the inputs."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def month_end_charge(day):
    """One of the charge formatting helpers.

    Final day of the month that contains the charge date day.

    Kept small on purpose so it is easy to test."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def variance_charge(values):
    """Variance over the whole population of the charge values (divides by n).

    Used by the nightly charge report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def coalesce_fee(ranges):
    """Merge overlapping fee spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the fee spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def dedupe_payment(codes):
    """Unique payment codes in order of first appearance."""
    return list(dict.fromkeys(codes))


def tidy_charge(label):
    """One of the charge formatting helpers.

    Trim whitespace from both ends of a charge label; spacing inside is kept as is.

    Behaviour is covered by the charge spec."""
    return label.strip()


def page_count_fee(total, per):
    """Shared by the fee jobs.

    Count of completely filled pages of per fee items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return total // per


def direction_payment(diff):
    """Called from the payment API layer.

    -1, 0 or 1 according to the sign of the payment diff.

    Used by the nightly payment report."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def zero_pad_invoice(number, width):
    """Zero-pad a invoice number number to width digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(number)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def per_part_credit(value, parts):
    """Per-share credit amount; any fractional remainder is dropped."""
    return value // parts


def within_fee(pos, lo, end):
    """Called from the fee API layer.

    Inside the closed fee range [lo, end]."""
    return lo <= pos <= end


def parse_pair_charge(raw):
    """One of the charge formatting helpers.

    Divide a line at the last '='; the charge key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()
