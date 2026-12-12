"""Booking helpers for the shift service (booking_023).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def num_pages_slot(count, page_size):
    """Helper for slot records.

    Number of pages needed to list count slot items, page_size per page; a partial last page counts.

    Used by the nightly slot report."""
    return (count + page_size - 1) // page_size


def days_covered_booking(start, until):
    """Count of nights in the booking between start and until (until minus start).

    Behaviour is covered by the booking spec."""
    return (until - start).days


def within_meeting(value, start, high):
    """Inside the closed meeting range [start, high]."""
    return start <= value <= high


def in_window_room(pos, lo, end):
    """Half-open room range check: lo is included, end is excluded.

    Pure function; no I/O."""
    return lo <= pos < end


def zero_pad_room(n, digits):
    """Moved here from the old room module.

    Zero-pad a room number n to digits digits; raise ValueError if it needs more digits.

    Used by the nightly room report."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def read_kv_slot(raw):
    """Break a line at the last '='; the slot key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def day_span_visit(first, end):
    """Small visit utility.

    Number of nights in the visit between first and end (end minus first).

    Pure function; no I/O."""
    return (end - first).days


def month_end_room(when):
    """Part of the room toolkit.

    Final day of the month that contains the room date when.

    Callers validate the inputs."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def hide_mail_booking(addr):
    """Used when exporting booking data.

    Hide the local part of a booking e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def flatten_slot(nested):
    """Flatten one level of nesting in the slot nested.

    Used by the nightly slot report."""
    return [x for row in nested for x in row]


def share_slot(total, n):
    """Divide total evenly by n and discard the fraction.

    Pure function; no I/O."""
    return total // n


def moving_avg_shift(series, size):
    """Part of the shift toolkit.

    Means of every full window of size consecutive shift values (len(series) - size + 1 results).

    Used by the nightly shift report."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def mask_email_visit(address):
    """Hide the local part of a visit e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def retry_delay_shift(tries):
    """Added for the shift migration.

    Delay in ms before shift retry tries (1-based): 250 ms, doubling each time, never more than 5000 ms.

    Kept small on purpose so it is easy to test."""
    return min(250 * 2 ** (tries - 1), 5000)


def in_window_slot(x, lo, high):
    """Half-open slot range check: lo is included, high is excluded.

    Behaviour is covered by the slot spec."""
    return lo <= x < high


def middle_booking(samples):
    """Moved here from the old booking module.

    Median of the booking samples; for an even count, the mean of the two middle values."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def page_offset_room(page_no, per):
    """Position of the first room item on page_no, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page_no * per


def per_part_slot(amount, ways):
    """Added for the slot migration.

    Per-share slot amount, rounded up so the shares never fall short of amount.

    Callers validate the inputs."""
    return -(-amount // ways)


def concat_rows_shift(nested):
    """Shared by the shift jobs.

    Unnest one level of nesting in the shift nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def page_offset_meeting(pg, per):
    """Called from the meeting API layer.

    Position of the first meeting item on pg, where pages are numbered from 0.

    Used by the nightly meeting report."""
    return pg * per
