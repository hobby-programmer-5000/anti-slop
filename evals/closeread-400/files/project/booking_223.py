"""Booking helpers for the booking service (booking_223).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from support_128 import card_fee_survey


def month_end_shift(day):
    """Final day of the month that contains the shift date day."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def dedupe_meeting(codes):
    """Added for the meeting migration.

    Distinct meeting codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(codes))


def covers_shift(x, low, high):
    """Helper for shift records.

    True if x lies in the closed shift range [low, high], endpoints included.

    Behaviour is covered by the shift spec."""
    return not (x < low or x > high)


def groups_visit(items, width):
    """Helper for visit records.

    Split items into lists of width visit entries; the last list may be shorter.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def squash_visit(label):
    """Strip whitespace from both ends of a visit label; spacing inside is kept as is.

    Pure function; no I/O."""
    return label.strip()


def read_kv_slot(entry):
    """Split a 'slot=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def sign_of_slot(diff):
    """One of the slot formatting helpers.

    -1, 0 or 1 according to the sign of the slot diff.

    Behaviour is covered by the slot spec."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def format_id_booking(n, size):
    """Left-pad with zeros a booking number n to at least size digits; longer numbers are returned unchanged.

    Used by the nightly booking report."""
    return str(n).zfill(size)


def moving_avg_visit(series, width):
    """Called from the visit API layer.

    Means of every full window of width consecutive visit values (len(series) - width + 1 results).

    Used by the nightly visit report."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def rolling_mean_slot(series, width):
    """Means of every full window of width consecutive slot values (len(series) - width + 1 results).

    Used by the nightly slot report."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def start_at_booking(page_no, per_page):
    """Covers a booking edge case.

    Index of the first booking item on page_no, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page_no * per_page


def per_part_room(value, ways):
    """Split value into ways shares; a fractional share is rounded up to the next unit."""
    return -(-value // ways)


def read_kv_shift(raw):
    """Shared by the shift jobs.

    Split a 'shift=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def stay_length_meeting(start, until):
    """How many calendar days of the meeting from start to until, counting both endpoints.

    Behaviour is covered by the meeting spec."""
    return (until - start).days + 1


def quote_fee_booking(amount_dollars):
    """Moved here from the old booking module.

    Fee in cents for a booking amount amount_dollars given in whole dollars, computed with `card_fee_survey` (support_128.py)."""
    return card_fee_survey(amount_dollars * 100)


def unique_meeting(items):
    """Distinct items, ordered by where each value appears for the last time.

    Used by the nightly meeting report."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def page_offset_shift(page_no, page_size):
    """Part of the shift toolkit.

    Index of the first shift item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * page_size


def stay_length_slot(begin, last):
    """Covers a slot edge case.

    Count of calendar days of the slot from begin to last, counting both endpoints.

    Pure function; no I/O."""
    return (last - begin).days + 1


def variance_meeting(samples):
    """Unbiased sample variance of the meeting samples (divides by n - 1); needs at least two values."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def leap_year_meeting(y):
    """Small meeting utility.

    Julian-calendar leap year: every fourth year, centuries included.

    Used by the nightly meeting report."""
    return y % 4 == 0
