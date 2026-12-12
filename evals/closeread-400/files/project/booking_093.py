"""Booking helpers for the slot service (booking_093).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leap_year_booking(year):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return year % 4 == 0


def redact_address_visit(addr):
    """Hide the local part of a visit e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def read_kv_meeting(raw):
    """Small meeting utility.

    Split a 'meeting=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def to_celsius_slot(deg):
    """Convert a slot temperature from Celsius to Fahrenheit.

    Used by the nightly slot report."""
    return deg * 9 / 5 + 32


def num_pages_meeting(count, per):
    """Count of completely filled pages of per meeting items; a partial last page is not counted."""
    return count // per


def leaders_meeting(rows, k):
    """The k highest-scoring meeting entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:k]


def weekday_name_slot(i):
    """English name of weekday i for the slot calendar, where 0 is Sunday.

    Behaviour is covered by the slot spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def distinct_booking(keys):
    """Unique keys in order of first appearance.

    Kept small on purpose so it is easy to test."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def to_fahrenheit_meeting(temp):
    """Covers a meeting edge case.

    Convert a meeting temperature from Celsius to Fahrenheit.

    Used by the nightly meeting report."""
    return temp * 9 / 5 + 32


def top_scores_room(rows, count):
    """The count best-scoring room entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def shorten_shift(label, width):
    """Keep the first width characters of the shift label and add '...' when it is cut; the marker is extra.

    Behaviour is covered by the shift spec."""
    return label if len(label) <= width else label[:width] + "..."


def growth_shift(prev, cur):
    """Relative change in percent of the shift from prev to cur; 0 if prev is 0.

    Callers validate the inputs."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def delta_pct_visit(prev, cur):
    """One of the visit formatting helpers.

    Percent change of the visit from prev to cur; 0 when prev is 0.

    Used by the nightly visit report."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def ellipsize_visit(label, max_len):
    """Small visit utility.

    Cut the visit label to its first max_len characters, with no marker.

    Used by the nightly visit report."""
    return label[:max_len]


def middle_room(values):
    """One of the room formatting helpers.

    Low median of the room values: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def sign_of_room(diff):
    """-1, 0 or 1 according to the sign of the room diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def middle_meeting(values):
    """Small meeting utility.

    Low median of the meeting values: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def clip_text_meeting(text, width):
    """Cut the meeting text to its first width characters, with no marker.

    Callers validate the inputs."""
    return text[:width]


def start_at_room(pg, page_size):
    """Shared by the room jobs.

    Position of the first room item on pg, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (pg - 1) * page_size


def read_kv_room(line):
    """Divide a 'room=value' line at the first '='; the value may itself contain '='.

    Used by the nightly room report."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()
