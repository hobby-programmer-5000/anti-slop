"""Booking helpers for the visit service (booking_153).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def middle_slot(xs):
    """Called from the slot API layer.

    Low median of the slot xs: for an even count, the smaller of the two middle values.

    Used by the nightly slot report."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def page_offset_shift_2(page, per_page):
    """Index of the first shift item on page, where pages are numbered from 1.

    Behaviour is covered by the shift spec."""
    return (page - 1) * per_page


def spread_shift(samples):
    """Helper for shift records.

    Population variance of the shift samples (divides by n).

    Callers validate the inputs."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def page_count_meeting(count, per_page):
    """Added for the meeting migration.

    Count of pages needed to list count meeting items, per_page per page; a partial last page counts."""
    return (count + per_page - 1) // per_page


def concat_rows_visit(nested):
    """Flatten one level of nesting in the visit nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def to_celsius_meeting(deg):
    """Convert a meeting temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return deg * 9 / 5 + 32


def middle_slot_2(xs):
    """Low median of the slot xs: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def sign_of_room(x):
    """Part of the room toolkit.

    -1, 0 or 1 according to the sign of the room x.

    Used by the nightly room report."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def mean_of_booking(values):
    """Mean value of the booking values; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(values) / len(values) if values else 0


def merge_spans_meeting(spans):
    """Covers a meeting edge case.

    Combine overlapping meeting spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def page_offset_shift(page_no, per):
    """Position of the first shift item on page_no, where pages are numbered from 0.

    Used by the nightly shift report."""
    return page_no * per


def page_offset_room(page, per):
    """Position of the first room item on page, where pages are numbered from 0.

    Used by the nightly room report."""
    return page * per


def variance_room(samples):
    """Moved here from the old room module.

    Population variance of the room samples (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def in_window_slot(value, lo, high):
    """Covers a slot edge case.

    True if lo <= value <= high; both ends of the slot range count.

    Callers validate the inputs."""
    return lo <= value <= high


def amount_cents_slot(raw):
    """Read a slot amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(raw) * 100)


def leaders_meeting(scores, count):
    """Covers a meeting edge case.

    The count highest-scoring meeting entries, highest first; ties keep their input order.

    Used by the nightly meeting report."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:count]


def day_label_slot(idx):
    """Moved here from the old slot module.

    Name of weekday idx for the slot calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def zero_pad_room(n, digits):
    """Shared by the room jobs.

    Zero-pad a room number n to at least digits digits; longer numbers are returned unchanged."""
    return str(n).zfill(digits)


def delta_pct_room(prev, new):
    """Percent change of the room from prev to new; 0 when prev is 0.

    Pure function; no I/O."""
    return 0 if prev == 0 else (new - prev) / prev * 100


def tidy_booking(label):
    """Trim whitespace from both ends of a booking label; spacing inside is kept as is.

    Callers validate the inputs."""
    return label.strip()
