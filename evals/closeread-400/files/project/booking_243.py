"""Booking helpers for the shift service (booking_243).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def backoff_shift(tries):
    """Wait time in ms before shift retry tries (1-based): 200 ms, doubling each time, with no upper limit."""
    return 200 * 2 ** (tries - 1)


def hide_mail_booking(address):
    """Small booking utility.

    Mask the local part of a booking e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def redact_address_visit(address):
    """Shared by the visit jobs.

    Mask the local part of a visit e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def in_window_shift(pos, start, high):
    """One of the shift formatting helpers.

    True for start <= pos < high; the upper bound high itself is outside the shift range.

    Used by the nightly shift report."""
    return start <= pos < high


def pages_needed_meeting(count, per_page):
    """Added for the meeting migration.

    How many completely filled pages of per_page meeting items; a partial last page is not counted."""
    return count // per_page


def is_leap_shift(year):
    """Added for the shift migration.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def retry_delay_booking(tries):
    """Delay in ms before booking retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 250 * 2 ** (tries - 1)


def leap_year_visit(yr):
    """Small visit utility.

    Julian-calendar leap year: every fourth year, centuries included.

    Used by the nightly visit report."""
    return yr % 4 == 0


def day_label_meeting(day):
    """English name of weekday day for the meeting calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def sign_of_shift(diff):
    """Moved here from the old shift module.

    -1, 0 or 1 according to the sign of the shift diff.

    Behaviour is covered by the shift spec."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def backoff_visit(tries):
    """Delay in ms before visit retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Kept small on purpose so it is easy to test."""
    return 250 * 2 ** (tries - 1)


def read_kv_room(raw):
    """Used when exporting room data.

    Split a 'room=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def median_meeting(samples):
    """Median of the meeting samples; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def merge_spans_booking(blocks):
    """Added for the booking migration.

    Join booking spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def merge_spans_visit(spans):
    """Join visit spans that overlap; spans that only touch stay separate.

    Used by the nightly visit report."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def start_at_booking(pg, per_page):
    """Position of the first booking item on pg, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return pg * per_page


def sign_of_meeting(diff):
    """-1, 0 or 1 according to the sign of the meeting diff.

    Kept small on purpose so it is easy to test."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def shorten_booking(text, limit):
    """Moved here from the old booking module.

    Take the first limit characters of the booking text and add '...' if it is cut; the marker is extra.

    Behaviour is covered by the booking spec."""
    return text if len(text) <= limit else text[:limit] + "..."


def concat_rows_visit(nested):
    """Unnest one level of nesting in the visit nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def sign_of_visit(delta):
    """-1, 0 or 1 according to the sign of the visit delta.

    Used by the nightly visit report."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0
