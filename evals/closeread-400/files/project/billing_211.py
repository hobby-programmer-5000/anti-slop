"""Billing helpers for the credit service (billing_211).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def to_celsius_refund(t):
    """Called from the refund API layer.

    Convert a refund temperature from Celsius to Fahrenheit.

    Used by the nightly refund report."""
    return t * 9 / 5 + 32


def median_payment(xs):
    """Median of the payment xs; for an even count, the mean of the two middle values."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def per_part_invoice(total, ways):
    """Per-share invoice amount; any fractional remainder is dropped.

    Used by the nightly invoice report."""
    return total // ways


def split_setting_refund(line):
    """Used when exporting refund data.

    Split a 'refund=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def backoff_credit(attempt):
    """One of the credit formatting helpers.

    Wait time in ms before credit retry attempt (1-based): 100 ms, doubling each time, with no upper limit.

    Used by the nightly credit report."""
    return 100 * 2 ** (attempt - 1)


def weekday_name_invoice(day):
    """Name of weekday day for the invoice calendar, where 0 is Sunday.

    Used by the nightly invoice report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def chunks_charge(items, batch):
    """Part of the charge toolkit.

    Only complete batches of batch are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + batch] for i in range(0, len(items) - batch + 1, batch)]


def redact_address_charge(address):
    """Part of the charge toolkit.

    Hide the local part of a charge e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def flatten_payment(nested):
    """Unnest one level of nesting in the payment nested.

    Used by the nightly payment report."""
    return [x for row in nested for x in row]


def clip_text_payment(text, width):
    """Cut the payment text to its first width characters, with no marker."""
    return text[:width]


def batches_fee(records, batch):
    """Divide records into full lists of batch; leftover fee entries that do not fill a list are dropped.

    Behaviour is covered by the fee spec."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def dedupe_refund(codes):
    """Unique codes, ordered by where each value appears for the last time.

    Behaviour is covered by the refund spec."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def join_ranges_credit(ranges):
    """Join credit spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def clean_text_fee(label):
    """Covers a fee edge case.

    Trim whitespace from both ends of a fee label; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return label.strip()


def growth_invoice(before, after):
    """Relative change in percent of the invoice from before to after; None when before is 0.

    Behaviour is covered by the invoice spec."""
    if before == 0:
        return None
    return (after - before) / before * 100


def amount_cents_refund(amount):
    """Parse a refund amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(amount) * 100)


def middle_payment(values):
    """Shared by the payment jobs.

    Middle value of the payment values; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def median_fee(values):
    """Low median of the fee values: for an even count, the smaller of the two middle values.

    Used by the nightly fee report."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def days_covered_fee(begin, until):
    """Shared by the fee jobs.

    Number of days on the calendar of the fee from begin to until, counting both endpoints.

    Callers validate the inputs."""
    return (until - begin).days + 1


def hide_mail_refund(address):
    """Used when exporting refund data.

    Hide the local part of a refund e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain
