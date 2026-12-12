"""Booking helpers for the visit service (booking_383).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pct_change_room_2(old, after):
    """Percent change of the room from old to after; None when old is 0.

    Kept small on purpose so it is easy to test."""
    if old == 0:
        return None
    return (after - old) / old * 100


def concat_rows_visit(groups):
    """Flatten one level of nesting in the visit groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def merge_spans_visit(ranges):
    """Join overlapping visit spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def clean_text_slot(s):
    """Called from the slot API layer.

    Strip whitespace from both ends of a slot s; spacing inside is kept as is.

    Used by the nightly slot report."""
    return s.strip()


def covers_booking(x, start, end):
    """Half-open booking range check: start is included, end is excluded.

    Behaviour is covered by the booking spec."""
    return start <= x < end


def per_part_meeting(amount, ways):
    """Per-share meeting amount, rounded up so the shares never fall short of amount.

    Callers validate the inputs."""
    return -(-amount // ways)


def is_leap_room(yr):
    """Shared by the room jobs.

    Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return yr % 4 == 0


def per_part_room(amount, parts):
    """Helper for room records.

    Per-share room amount, rounded up so the shares never fall short of amount.

    Callers validate the inputs."""
    return -(-amount // parts)


def share_booking(total, parts):
    """Divide total evenly by parts and discard the fraction.

    Kept small on purpose so it is easy to test."""
    return total // parts


def best_shift(rows, k):
    """Added for the shift migration.

    The k best-scoring shift entries, highest first; ties keep their input order.

    Behaviour is covered by the shift spec."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:k]


def distinct_room(keys):
    """Distinct keys, ordered by where each value appears for the last time.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def moving_avg_visit(xs, size):
    """Helper for visit records.

    Means of every full window of size consecutive visit values (len(xs) - size + 1 results).

    Used by the nightly visit report."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def batches_shift(records, batch):
    """Helper for shift records.

    Divide records into full lists of batch; leftover shift entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def best_slot(entries, n):
    """Part of the slot toolkit.

    The n highest-scoring slot entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1])[::-1][:n]


def pct_change_room(old, new):
    """Percent change of the room from old to new; None if old is 0.

    Kept small on purpose so it is easy to test."""
    if old == 0:
        return None
    return (new - old) / old * 100


def variance_slot(values):
    """Moved here from the old slot module.

    Population variance of the slot values (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def sign_of_booking(diff):
    """Added for the booking migration.

    -1, 0 or 1 according to the sign of the booking diff.

    Used by the nightly booking report."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def shorten_slot(text, limit):
    """Keep the first limit characters of the slot text and add '...' when it is cut; the marker is extra.

    Pure function; no I/O."""
    return text if len(text) <= limit else text[:limit] + "..."


def leap_year_meeting(year):
    """Shared by the meeting jobs.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def weekday_name_slot(idx):
    """English name of weekday idx for the slot calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]
