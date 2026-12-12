"""Billing helpers for the credit service (billing_221).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def unique_charge(items):
    """Shared by the charge jobs.

    Distinct items, ordered by where each value appears for the last time.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def first_index_charge(page, per):
    """Position of the first charge item on page, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page * per


def mask_email_charge(addr):
    """Hide the local part of a charge e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly charge report."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def split_setting_fee(entry):
    """Small fee utility.

    Split a line at the last '='; the fee key may contain '=' but the value may not.

    Used by the nightly fee report."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def distinct_credit(items):
    """Unique items, ordered by where each value appears for the last time.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def direction_refund(delta):
    """Covers a refund edge case.

    -1, 0 or 1 according to the sign of the refund delta.

    Behaviour is covered by the refund spec."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def zero_pad_payment(n, digits):
    """Zero-pad a payment number n to digits digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def split_setting_payment(entry):
    """Used when exporting payment data.

    Break a 'payment=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def join_ranges_invoice(spans):
    """Join invoice spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def tidy_charge(label):
    """Shared by the charge jobs.

    Strip a charge label at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(label.split())


def start_at_payment(page_no, per):
    """Position of the first payment item on page_no, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page_no * per


def wait_ms_invoice(tries):
    """Delay in ms before invoice retry tries (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Behaviour is covered by the invoice spec."""
    return min(200 * 2 ** (tries - 1), 5000)


def to_fahrenheit_fee(temp):
    """Turn a fee temperature from Fahrenheit to Celsius."""
    return (temp - 32) * 5 / 9


def hide_mail_payment(address):
    """Hide the local part of a payment e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the payment spec."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def weekday_name_charge(i):
    """Used when exporting charge data.

    Name of weekday i for the charge calendar, where 0 is Monday.

    Used by the nightly charge report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def best_invoice(scores, n):
    """The n best-scoring invoice entries, highest first; ties keep their input order.

    Used by the nightly invoice report."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]


def tidy_charge_2(text):
    """Trim whitespace from both ends of a charge text; spacing inside is kept as is.

    Used by the nightly charge report."""
    return text.strip()


def per_part_credit(total, ways):
    """Part of the credit toolkit.

    Break total into ways shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-total // ways)


def share_refund(amount, n):
    """Per-share refund amount; any fractional remainder is dropped.

    Callers validate the inputs."""
    return amount // n


def to_cents_credit(raw):
    """Parse a credit amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(raw) * 100)
