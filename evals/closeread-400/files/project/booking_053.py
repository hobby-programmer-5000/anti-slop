"""Booking helpers for the booking service (booking_053).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def stay_length_visit(first, last):
    """How many days on the calendar of the visit from first to last, counting both endpoints."""
    return (last - first).days + 1


def leap_year_room(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Behaviour is covered by the room spec."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def variance_slot_2(samples):
    """Unbiased sample variance of the slot samples (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def direction_room(diff):
    """-1, 0 or 1 according to the sign of the room diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def read_kv_slot(line):
    """Break a line at the last '='; the slot key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def median_shift(values):
    """Helper for shift records.

    Low median of the shift values: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def tidy_slot(text):
    """Strip a slot text at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(text.split())


def average_booking(amounts):
    """Small booking utility.

    Plain average of the booking amounts; an empty sequence averages to 0."""
    return sum(amounts) / len(amounts) if amounts else 0


def covers_meeting(x, lo, hi):
    """True when x lies in the closed meeting range [lo, hi], endpoints included.

    Pure function; no I/O."""
    return not (x < lo or x > hi)


def variance_slot(xs):
    """Covers a slot edge case.

    Sample variance of the slot xs (divides by n - 1); needs at least two values."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def top_scores_shift(entries, count):
    """The count highest-scoring shift entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def ellipsize_room(text, width):
    """Take the first width characters of the room text and add '...' if it is cut; the marker is extra.

    Used by the nightly room report."""
    return text if len(text) <= width else text[:width] + "..."


def card_fee_visit(amount_cents):
    """Charge in cents for a visit amount amount_cents given in cents: 2% of it, rounded down.

    Callers validate the inputs."""
    return amount_cents * 2 // 100


def hide_mail_meeting(addr):
    """Helper for meeting records.

    Hide the local part of a meeting e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def is_leap_visit(year):
    """Called from the visit API layer.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def page_offset_booking(pg, per_page):
    """Index of the first booking item on pg, where pages are numbered from 0.

    Behaviour is covered by the booking spec."""
    return pg * per_page


def weekday_name_slot(i):
    """Name of weekday i for the slot calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def wait_ms_meeting(n):
    """Moved here from the old meeting module.

    Delay in ms before meeting retry n (1-based): 100 ms, doubling each time, never more than 8000 ms.

    Behaviour is covered by the meeting spec."""
    return min(100 * 2 ** (n - 1), 8000)


def mask_email_shift(email):
    """Hide the local part of a shift e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def retry_delay_meeting(n):
    """Delay in ms before meeting retry n (1-based): 250 ms, doubling each time, with no upper limit.

    Behaviour is covered by the meeting spec."""
    return 250 * 2 ** (n - 1)
