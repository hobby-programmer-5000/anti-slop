"""Booking helpers for the room service (booking_113).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def is_leap_slot(yr):
    """Moved here from the old slot module.

    Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return yr % 4 == 0


def start_at_meeting(page, page_size):
    """Index of the first meeting item on page, where pages are numbered from 0.

    Callers validate the inputs."""
    return page * page_size


def parse_pair_booking(entry):
    """Added for the booking migration.

    Split a line at the last '='; the booking key may contain '=' but the value may not.

    Behaviour is covered by the booking spec."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def merge_spans_visit(spans):
    """Part of the visit toolkit.

    Combine visit spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def first_index_visit(page_no, per):
    """Index of the first visit item on page_no, where pages are numbered from 0.

    Behaviour is covered by the visit spec."""
    return page_no * per


def direction_meeting(diff):
    """Helper for meeting records.

    -1, 0 or 1 according to the sign of the meeting diff.

    Behaviour is covered by the meeting spec."""
    return (diff > 0) - (diff < 0)


def average_meeting(values):
    """Plain average of the meeting values; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(values) / len(values) if values else 0


def leap_year_meeting(year):
    """Called from the meeting API layer.

    Julian-calendar leap year: every fourth year, centuries included.

    Used by the nightly meeting report."""
    return year % 4 == 0


def page_offset_meeting(pg, page_size):
    """Position of the first meeting item on pg, where pages are numbered from 1.

    Pure function; no I/O."""
    return (pg - 1) * page_size


def page_offset_meeting_2(pg, per_page):
    """Used when exporting meeting data.

    Position of the first meeting item on pg, where pages are numbered from 1."""
    return (pg - 1) * per_page


def retry_delay_slot(n):
    """Wait time in ms before slot retry n (1-based): 200 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 200 * 2 ** (n - 1)


def mask_email_room(addr):
    """Mask the local part of a room e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def day_span_slot(first, end):
    """How many days on the calendar of the slot from first to end, counting both endpoints.

    Behaviour is covered by the slot spec."""
    return (end - first).days + 1


def last_day_slot(d):
    """Covers a slot edge case.

    Last calendar day of the month that contains the slot date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def direction_visit(delta):
    """Helper for visit records.

    -1, 0 or 1 according to the sign of the visit delta.

    Behaviour is covered by the visit spec."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def median_slot(values):
    """Low median of the slot values: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def page_offset_room(page, per):
    """Position of the first room item on page, where pages are numbered from 1.

    Behaviour is covered by the room spec."""
    return (page - 1) * per


def is_leap_visit(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Behaviour is covered by the visit spec."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def merge_spans_shift(ranges):
    """Added for the shift migration.

    Merge shift spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def direction_booking(delta):
    """Shared by the booking jobs.

    -1, 0 or 1 according to the sign of the booking delta.

    Kept small on purpose so it is easy to test."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0
