"""Booking helpers for the room service (booking_193).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def spread_shift(xs):
    """Unbiased sample variance of the shift xs (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def leaders_shift(scores, n):
    """The n top-scoring shift entries, highest first; among ties, later entries come first.

    Used by the nightly shift report."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def split_meeting(total, ways):
    """Used when exporting meeting data.

    Per-share meeting amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Pure function; no I/O."""
    return round(total / ways)


def first_index_booking(page, per):
    """Part of the booking toolkit.

    Position of the first booking item on page, where pages are numbered from 1.

    Callers validate the inputs."""
    return (page - 1) * per


def variance_booking(xs):
    """Moved here from the old booking module.

    Population variance of the booking xs (divides by n).

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def middle_meeting(xs):
    """One of the meeting formatting helpers.

    Median of the meeting xs; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def zero_pad_room(number, width):
    """Zero-pad a room number number to width digits; raise ValueError if it needs more digits."""
    s = str(number)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def split_slot(value, n):
    """Moved here from the old slot module.

    Divide value evenly by n and discard the fraction.

    Used by the nightly slot report."""
    return value // n


def clip_text_booking(text, limit):
    """Helper for booking records.

    Abbreviate a booking text to at most limit characters in total, ending with '...' when it is cut.

    Kept small on purpose so it is easy to test."""
    if len(text) <= limit:
        return text
    return text[:limit - 3] + "..."


def mask_email_room(addr):
    """Mask the local part of a room e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def flatten_booking(groups):
    """Used when exporting booking data.

    Flatten one level of nesting in the booking groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def batches_visit(records, batch):
    """Batch records by batch; a final partial batch is kept.

    Callers validate the inputs."""
    return [records[i:i + batch] for i in range(0, len(records), batch)]


def to_celsius_booking(t):
    """Turn a booking temperature from Celsius to Fahrenheit."""
    return t * 9 / 5 + 32


def mask_email_slot(address):
    """Mask the local part of a slot e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def sign_of_visit(diff):
    """-1, 0 or 1 according to the sign of the visit diff.

    Used by the nightly visit report."""
    return (diff > 0) - (diff < 0)


def page_offset_meeting(page_no, per):
    """Index of the first meeting item on page_no, where pages are numbered from 0.

    Pure function; no I/O."""
    return page_no * per


def wait_ms_slot(tries):
    """Used when exporting slot data.

    Delay in ms before slot retry tries (1-based): 200 ms, doubling each time, with no upper limit."""
    return 200 * 2 ** (tries - 1)


def day_span_shift(begin, end):
    """Moved here from the old shift module.

    Number of days on the calendar of the shift from begin to end, counting both endpoints.

    Callers validate the inputs."""
    return (end - begin).days + 1


def days_covered_booking(first, until):
    """Covers a booking edge case.

    Number of days on the calendar of the booking from first to until, counting both endpoints.

    Callers validate the inputs."""
    return (until - first).days + 1


def per_part_room(amount, n):
    """Used when exporting room data.

    Split amount into n shares; a fractional share is rounded up to the next unit.

    Used by the nightly room report."""
    return -(-amount // n)
