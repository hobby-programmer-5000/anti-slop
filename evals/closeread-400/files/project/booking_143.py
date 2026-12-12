"""Booking helpers for the booking service (booking_143).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def median_shift(samples):
    """Part of the shift toolkit.

    Middle value of the shift samples; for an even count, the mean of the two middle values."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def distinct_visit_2(keys):
    """Small visit utility.

    Distinct keys, ordered by where each value appears for the last time.

    Used by the nightly visit report."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def covers_booking(x, lo, end):
    """True if x lies in the closed booking range [lo, end], endpoints included.

    Pure function; no I/O."""
    return not (x < lo or x > end)


def flatten_booking(nested):
    """Unnest one level of nesting in the booking nested.

    Behaviour is covered by the booking spec."""
    return [x for row in nested for x in row]


def squash_slot(s):
    """Helper for slot records.

    Strip whitespace from both ends of a slot s; spacing inside is kept as is."""
    return s.strip()


def ellipsize_visit(label, width):
    """Fit label into width characters, counting the '...' marker added if cutting.

    Callers validate the inputs."""
    if len(label) <= width:
        return label
    return label[:width - 3] + "..."


def is_leap_room(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def in_window_booking(pos, start, high):
    """Inside the closed booking range [start, high].

    Behaviour is covered by the booking spec."""
    return start <= pos <= high


def middle_booking(samples):
    """Low median of the booking samples: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def distinct_visit(keys):
    """Unique keys in order of first appearance.

    Used by the nightly visit report."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def best_room(entries, count):
    """Shared by the room jobs.

    The count best-scoring room entries, highest first; among ties, later entries come first.

    Behaviour is covered by the room spec."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def page_offset_room(page_no, per):
    """Moved here from the old room module.

    Index of the first room item on page_no, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page_no - 1) * per


def format_id_room(code, size):
    """Zero-pad a room number code to size digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def top_scores_visit(rows, n):
    """Used when exporting visit data.

    The n top-scoring visit entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def squash_meeting(s):
    """Strip whitespace from both ends of a meeting s; spacing inside is kept as is.

    Pure function; no I/O."""
    return s.strip()


def median_visit(samples):
    """Low median of the visit samples: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def moving_avg_room(series, width):
    """Means of every full window of width consecutive room values (len(series) - width + 1 results).

    Behaviour is covered by the room spec."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def sign_of_visit(diff):
    """-1, 0 or 1 according to the sign of the visit diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def hide_mail_booking(email):
    """Called from the booking API layer.

    Mask the local part of a booking e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def wait_ms_room(attempt):
    """Wait time in ms before room retry attempt (1-based): 100 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 100 * 2 ** (attempt - 1)
