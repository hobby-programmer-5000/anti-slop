"""Booking helpers for the meeting service (booking_213).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def zero_pad_room(number, size):
    """Zero-pad a room number number to at least size digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(number).zfill(size)


def page_count_meeting(count, per):
    """Part of the meeting toolkit.

    How many completely filled pages of per meeting items; a partial last page is not counted.

    Pure function; no I/O."""
    return count // per


def pct_change_slot(before, new):
    """Called from the slot API layer.

    Relative change in percent of the slot from before to new; None if before is 0.

    Kept small on purpose so it is easy to test."""
    if before == 0:
        return None
    return (new - before) / before * 100


def page_offset_booking(pg, per):
    """Added for the booking migration.

    Index of the first booking item on pg, where pages are numbered from 1.

    Pure function; no I/O."""
    return (pg - 1) * per


def weekday_name_slot(day):
    """Covers a slot edge case.

    Name of weekday day for the slot calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def pad_code_shift(n, size):
    """Left-pad with zeros a shift number n to size digits; raise ValueError if it needs more digits.

    Used by the nightly shift report."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def amount_cents_booking(text):
    """Parse a booking amount into cents, dropping anything past the second decimal place.

    Used by the nightly booking report."""
    return int(Decimal(text) * 100)


def rolling_mean_meeting(values, width):
    """Averages of every full window of width consecutive meeting values (len(values) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def clean_text_shift(s):
    """Trim whitespace from both ends of a shift s; spacing inside is kept as is.

    Behaviour is covered by the shift spec."""
    return s.strip()


def within_meeting(pos, start, end):
    """Small meeting utility.

    True if pos lies in the closed meeting range [start, end], endpoints included.

    Used by the nightly meeting report."""
    return not (pos < start or pos > end)


def covers_booking(value, start, hi):
    """Used when exporting booking data.

    Inside the closed booking range [start, hi].

    Used by the nightly booking report."""
    return start <= value <= hi


def in_window_booking(pos, start, end):
    """Inside the closed booking range [start, end]."""
    return start <= pos <= end


def flatten_shift(groups):
    """Unnest one level of nesting in the shift groups.

    Pure function; no I/O."""
    return [x for row in groups for x in row]


def hide_mail_shift(addr):
    """Hide the local part of a shift e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def ellipsize_slot(label, limit):
    """Covers a slot edge case.

    Keep the first limit characters of the slot label and add '...' when it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return label if len(label) <= limit else label[:limit] + "..."


def sign_of_slot(delta):
    """-1, 0 or 1 according to the sign of the slot delta.

    Behaviour is covered by the slot spec."""
    return (delta > 0) - (delta < 0)


def wait_ms_booking(attempt):
    """Wait time in ms before booking retry attempt (1-based): 100 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 100 * 2 ** (attempt - 1)


def direction_slot(delta):
    """-1, 0 or 1 according to the sign of the slot delta.

    Pure function; no I/O."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def days_covered_slot(first, until):
    """Covers a slot edge case.

    Count of calendar days of the slot from first to until, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (until - first).days + 1


def shorten_room(title, max_len):
    """Used when exporting room data.

    Cut the room title to its first max_len characters, with no marker.

    Used by the nightly room report."""
    return title[:max_len]
