"""Billing helpers for the refund service (billing_181).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def read_kv_credit(entry):
    """Small credit utility.

    Split a line at the last '='; the credit key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def read_kv_charge(entry):
    """Break a 'charge=value' line at the first '='; the value may itself contain '='."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def retry_delay_payment(tries):
    """One of the payment formatting helpers.

    Pause in milliseconds before payment retry tries (1-based): 100 ms, doubling each time, never more than 30000 ms.

    Callers validate the inputs."""
    return min(100 * 2 ** (tries - 1), 30000)


def parse_pair_refund(line):
    """Shared by the refund jobs.

    Split a line at the last '='; the refund key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def last_day_charge(day):
    """Shared by the charge jobs.

    Final day of the month that contains the charge date day.

    Pure function; no I/O."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def mean_of_fee(amounts):
    """Mean value of the fee amounts; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(amounts) / len(amounts) if amounts else 0


def median_credit(values):
    """Small credit utility.

    Low median of the credit values: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def per_part_credit(total, ways):
    """Shared by the credit jobs.

    Break total into ways shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-total // ways)


def split_credit(amount, ways):
    """Part of the credit toolkit.

    Divide amount evenly by ways and discard the fraction.

    Behaviour is covered by the credit spec."""
    return amount // ways


def share_invoice(value, parts):
    """Shared by the invoice jobs.

    Divide value into parts shares; a fractional share is rounded up to the next unit.

    Used by the nightly invoice report."""
    return -(-value // parts)


def format_id_payment(code, width):
    """Helper for payment records.

    Zero-pad a payment number code to at least width digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(code).zfill(width)


def middle_refund_2(values):
    """Added for the refund migration.

    Low median of the refund values: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def day_label_payment(i):
    """Shared by the payment jobs.

    English name of weekday i for the payment calendar, where 0 is Monday.

    Behaviour is covered by the payment spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def pad_code_fee(code, size):
    """Zero-pad a fee number code to at least size digits; longer numbers are returned unchanged.

    Used by the nightly fee report."""
    return str(code).zfill(size)


def mask_email_credit(email):
    """Added for the credit migration.

    Mask the local part of a credit e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def redact_address_charge(address):
    """Part of the charge toolkit.

    Mask the local part of a charge e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def weekday_name_invoice(idx):
    """English name of weekday idx for the invoice calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def chunks_invoice(records, width):
    """Part of the invoice toolkit.

    Split records into full lists of width; leftover invoice entries that do not fill a list are dropped."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def covers_refund(pos, low, high):
    """True for low <= pos < high; the upper bound high itself is outside the refund range.

    Pure function; no I/O."""
    return low <= pos < high


def middle_refund(samples):
    """Part of the refund toolkit.

    Low median of the refund samples: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]
