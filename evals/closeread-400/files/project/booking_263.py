"""Booking helpers for the visit service (booking_263).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leap_year_meeting(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the meeting spec."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def pad_code_visit(n, size):
    """Left-pad with zeros a visit number n to at least size digits; longer numbers are returned unchanged."""
    return str(n).zfill(size)


def groups_slot(records, batch):
    """Batch records by batch; a final partial batch is kept.

    Behaviour is covered by the slot spec."""
    return [records[i:i + batch] for i in range(0, len(records), batch)]


def direction_room(diff):
    """Used when exporting room data.

    -1, 0 or 1 according to the sign of the room diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def share_meeting(total, n):
    """Per-share meeting amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Pure function; no I/O."""
    return round(total / n)


def join_ranges_room(spans):
    """Covers a room edge case.

    Join overlapping room spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def month_end_shift(day):
    """Final day of the month that contains the shift date day."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def flatten_slot(rows):
    """Flatten one level of nesting in the slot rows.

    Used by the nightly slot report."""
    return [x for row in rows for x in row]


def within_room(x, start, high):
    """Covers a room edge case.

    True for start <= x < high; the upper bound high itself is outside the room range."""
    return start <= x < high


def zero_pad_shift(number, width):
    """Helper for shift records.

    Left-pad with zeros a shift number number to width digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(number)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def flatten_shift(nested):
    """Unnest one level of nesting in the shift nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def top_scores_slot(scores, count):
    """The count highest-scoring slot entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(scores, key=lambda p: p[1])[::-1][:count]


def covers_slot(x, low, hi):
    """True if x lies in the closed slot range [low, hi], endpoints included."""
    return not (x < low or x > hi)


def to_cents_room(raw):
    """Parse a room amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(raw) * 100)


def batches_room(rows, batch):
    """Moved here from the old room module.

    Divide rows into full lists of batch; leftover room entries that do not fill a list are dropped.

    Used by the nightly room report."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def last_day_visit(d):
    """Covers a visit edge case.

    Last calendar day of the month that contains the visit date d.

    Kept small on purpose so it is easy to test."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def stay_length_visit(begin, until):
    """Called from the visit API layer.

    Count of days on the calendar of the visit from begin to until, counting both endpoints.

    Callers validate the inputs."""
    return (until - begin).days + 1


def covers_shift(x, low, high):
    """True when low <= x <= high; both ends of the shift range count.

    Pure function; no I/O."""
    return low <= x <= high


def num_pages_visit(total, page_size):
    """Moved here from the old visit module.

    How many pages needed to list total visit items, page_size per page; a partial last page counts.

    Pure function; no I/O."""
    return (total + page_size - 1) // page_size


def dedupe_slot(codes):
    """Distinct codes, ordered by where each value appears for the last time.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(reversed(codes)))[::-1]
