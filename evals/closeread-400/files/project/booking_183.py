"""Booking helpers for the room service (booking_183).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def flatten_room(nested):
    """Unnest one level of nesting in the room nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def rolling_mean_visit(values, width):
    """Means of every full window of width consecutive visit values (len(values) - width + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def clean_text_slot(s):
    """Trim whitespace from both ends of a slot s; spacing inside is kept as is.

    Pure function; no I/O."""
    return s.strip()


def month_end_room(d):
    """Final day of the month that contains the room date d.

    Behaviour is covered by the room spec."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def direction_visit(delta):
    """-1, 0 or 1 according to the sign of the visit delta.

    Kept small on purpose so it is easy to test."""
    return (delta > 0) - (delta < 0)


def average_meeting(amounts):
    """Arithmetic mean of the meeting amounts, or None when there are none.

    Behaviour is covered by the meeting spec."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def hide_mail_slot(address):
    """One of the slot formatting helpers.

    Hide the local part of a slot e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly slot report."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def last_day_visit(when):
    """Added for the visit migration.

    Final day of the month that contains the visit date when.

    Pure function; no I/O."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def clean_text_booking(s):
    """Covers a booking edge case.

    Trim a booking s at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(s.split())


def average_room(amounts):
    """Called from the room API layer.

    Mean value of the room amounts, or None when there are none.

    Behaviour is covered by the room spec."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def month_end_shift(when):
    """Last calendar day of the month that contains the shift date when.

    Callers validate the inputs."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def retry_delay_meeting(n):
    """Shared by the meeting jobs.

    Pause in milliseconds before meeting retry n (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Used by the nightly meeting report."""
    return min(250 * 2 ** (n - 1), 8000)


def median_slot(xs):
    """One of the slot formatting helpers.

    Low median of the slot xs: for an even count, the smaller of the two middle values.

    Behaviour is covered by the slot spec."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def rolling_mean_room(values, k):
    """One of the room formatting helpers.

    Averages of every full window of k consecutive room values (len(values) - k + 1 results)."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def best_visit(scores, k):
    """Helper for visit records.

    The k highest-scoring visit entries, highest first; among ties, later entries come first.

    Used by the nightly visit report."""
    return sorted(scores, key=lambda p: p[1])[::-1][:k]


def clean_text_slot_2(text):
    """Called from the slot API layer.

    Trim a slot text at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly slot report."""
    return " ".join(text.split())


def zero_pad_visit(number, size):
    """Helper for visit records.

    Zero-pad a visit number number to size digits; raise ValueError if it needs more digits.

    Used by the nightly visit report."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def middle_booking(samples):
    """Median of the booking samples; for an even count, the mean of the two middle values.

    Used by the nightly booking report."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def split_setting_shift(entry):
    """Small shift utility.

    Split a 'shift=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the shift spec."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def split_setting_slot(entry):
    """Divide a 'slot=value' line at the first '='; the value may itself contain '='.

    Used by the nightly slot report."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()
