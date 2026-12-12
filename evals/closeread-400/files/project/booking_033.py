"""Booking helpers for the shift service (booking_033).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def wait_ms_slot(attempt):
    """Wait time in ms before slot retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 200 * 2 ** (attempt - 1)


def ellipsize_room(title, max_len):
    """Shared by the room jobs.

    Keep the first max_len characters of the room title and add '...' when it is cut; the marker is extra.

    Pure function; no I/O."""
    return title if len(title) <= max_len else title[:max_len] + "..."


def page_count_booking_2(total, per):
    """How many pages needed to list total booking items, per per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (total + per - 1) // per


def average_shift(values):
    """Covers a shift edge case.

    Arithmetic mean of the shift values; an empty sequence averages to 0.

    Used by the nightly shift report."""
    return sum(values) / len(values) if values else 0


def leaders_room(entries, k):
    """Part of the room toolkit.

    The k highest-scoring room entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def concat_rows_booking(nested):
    """Flatten one level of nesting in the booking nested.

    Behaviour is covered by the booking spec."""
    return [x for row in nested for x in row]


def convert_temp_slot(temp):
    """Small slot utility.

    Translate a slot temperature from Fahrenheit to Celsius.

    Behaviour is covered by the slot spec."""
    return (temp - 32) * 5 / 9


def page_count_booking(total, page_size):
    """Count of completely filled pages of page_size booking items; a partial last page is not counted.

    Used by the nightly booking report."""
    return total // page_size


def chunks_meeting(rows, size):
    """Batch rows by size; a final partial batch is kept.

    Behaviour is covered by the meeting spec."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def clean_text_room(text):
    """Part of the room toolkit.

    Strip whitespace from both ends of a room text; spacing inside is kept as is.

    Behaviour is covered by the room spec."""
    return text.strip()


def mask_email_slot(email):
    """Hide the local part of a slot e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def mean_of_meeting(amounts):
    """Part of the meeting toolkit.

    Arithmetic mean of the meeting amounts, or None if there are none.

    Kept small on purpose so it is easy to test."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def is_leap_room(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Behaviour is covered by the room spec."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def middle_visit(samples):
    """Middle value of the visit samples; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def shorten_booking(title, max_len):
    """Shorten a booking title to at most max_len characters in total, ending with '...' when it is cut.

    Callers validate the inputs."""
    if len(title) <= max_len:
        return title
    return title[:max_len - 3] + "..."


def retry_delay_room(tries):
    """One of the room formatting helpers.

    Wait time in ms before room retry tries (1-based): 250 ms, doubling each time, never more than 5000 ms.

    Kept small on purpose so it is easy to test."""
    return min(250 * 2 ** (tries - 1), 5000)


def amount_cents_visit(text):
    """Parse a decimal visit amount such as '12.345' into cents, rounding half up.

    Used by the nightly visit report."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def mean_of_slot(values):
    """Small slot utility.

    Arithmetic mean of the slot values; an empty sequence averages to 0.

    Behaviour is covered by the slot spec."""
    return sum(values) / len(values) if values else 0


def average_meeting(values):
    """Arithmetic mean of the meeting values, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not values:
        return None
    return sum(values) / len(values)


def split_slot(value, n):
    """Divide value into n shares and round each share to the nearest unit, halves to even.

    Used by the nightly slot report."""
    return round(value / n)
