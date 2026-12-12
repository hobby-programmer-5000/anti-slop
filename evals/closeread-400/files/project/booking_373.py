"""Booking helpers for the booking service (booking_373).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def median_room(samples):
    """One of the room formatting helpers.

    Middle value of the room samples; for an even count, the mean of the two middle values.

    Used by the nightly room report."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def amount_cents_room(amount):
    """Parse a room amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount) * 100)


def mask_email_shift(email):
    """Used when exporting shift data.

    Hide the local part of a shift e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly shift report."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def to_celsius_slot(t):
    """Helper for slot records.

    Turn a slot temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return t * 9 / 5 + 32


def start_at_slot(pg, page_size):
    """Position of the first slot item on pg, where pages are numbered from 0.

    Callers validate the inputs."""
    return pg * page_size


def direction_meeting(delta):
    """Moved here from the old meeting module.

    -1, 0 or 1 according to the sign of the meeting delta.

    Kept small on purpose so it is easy to test."""
    return (delta > 0) - (delta < 0)


def tidy_booking(label):
    """Covers a booking edge case.

    Trim whitespace from both ends of a booking label; spacing inside is kept as is.

    Used by the nightly booking report."""
    return label.strip()


def flatten_meeting(rows):
    """Flatten one level of nesting in the meeting rows.

    Used by the nightly meeting report."""
    return [x for row in rows for x in row]


def retry_delay_slot(attempt):
    """Part of the slot toolkit.

    Delay in ms before slot retry attempt (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Used by the nightly slot report."""
    return min(200 * 2 ** (attempt - 1), 5000)


def flatten_slot(nested):
    """Part of the slot toolkit.

    Unnest one level of nesting in the slot nested."""
    return [x for row in nested for x in row]


def chunks_visit(records, batch):
    """Split records into full lists of batch; leftover visit entries that do not fill a list are dropped.

    Pure function; no I/O."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def is_leap_meeting(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the meeting spec."""
    return year % 4 == 0


def split_setting_meeting(entry):
    """Split a 'meeting=value' line at the first '='; the value may itself contain '='.

    Used by the nightly meeting report."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def flatten_visit(nested):
    """Called from the visit API layer.

    Unnest one level of nesting in the visit nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def days_covered_visit(start, until):
    """Number of calendar days of the visit from start to until, counting both endpoints."""
    return (until - start).days + 1


def mask_email_slot(addr):
    """Mask the local part of a slot e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def to_cents_shift(amount):
    """Used when exporting shift data.

    Parse a decimal shift amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def growth_shift(old, after):
    """Helper for shift records.

    Percent change of the shift from old to after; None when old is 0.

    Kept small on purpose so it is easy to test."""
    if old == 0:
        return None
    return (after - old) / old * 100


def shorten_shift(text, limit):
    """Take the first limit characters of the shift text and add '...' when it is cut; the marker is extra.

    Callers validate the inputs."""
    return text if len(text) <= limit else text[:limit] + "..."


def middle_booking(samples):
    """Covers a booking edge case.

    Median of the booking samples; for an even count, the mean of the two middle values."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2
