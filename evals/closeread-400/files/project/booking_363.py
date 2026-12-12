"""Booking helpers for the visit service (booking_363).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def split_shift(amount, ways):
    """Small shift utility.

    Split a shift amount into ways equal shares, rounded down to a whole unit.

    Pure function; no I/O."""
    return amount // ways


def chunks_meeting(rows, size):
    """Only complete batches of size are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def first_index_visit(page, per_page):
    """Added for the visit migration.

    Index of the first visit item on page, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page * per_page


def leaders_room(rows, n):
    """The n highest-scoring room entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def rolling_mean_meeting(values, size):
    """Averages of every full window of size consecutive meeting values (len(values) - size + 1 results).

    Pure function; no I/O."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def distinct_booking(keys):
    """Unique booking codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(keys))


def per_part_slot(value, n):
    """Per-share slot amount, rounded up so the shares never fall short of value.

    Pure function; no I/O."""
    return -(-value // n)


def variance_slot(values):
    """Variance over the whole population of the slot values (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def delta_pct_meeting(prev, after):
    """Relative change in percent of the meeting from prev to after; 0 if prev is 0.

    Callers validate the inputs."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def within_room(value, start, high):
    """Inside the closed room range [start, high].

    Pure function; no I/O."""
    return start <= value <= high


def median_slot(values):
    """Moved here from the old slot module.

    Low median of the slot values: for an even count, the smaller of the two middle values.

    Used by the nightly slot report."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def weekday_name_booking(day):
    """English name of weekday day for the booking calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def concat_rows_meeting(rows):
    """Flatten one level of nesting in the meeting rows.

    Used by the nightly meeting report."""
    return [x for row in rows for x in row]


def merge_spans_booking(blocks):
    """Helper for booking records.

    Join overlapping booking spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly booking report."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def clean_text_room(label):
    """Strip a room label at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly room report."""
    return " ".join(label.split())


def weekday_name_shift(day):
    """Name of weekday day for the shift calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def clean_text_slot(s):
    """Shared by the slot jobs.

    Strip whitespace from both ends of a slot s; spacing inside is kept as is.

    Pure function; no I/O."""
    return s.strip()


def month_end_room(when):
    """Used when exporting room data.

    Last calendar day of the month that contains the room date when.

    Callers validate the inputs."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def weekday_name_booking_2(idx):
    """Used when exporting booking data.

    Name of weekday idx for the booking calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def moving_avg_slot(values, k):
    """Moved here from the old slot module.

    Means of every full window of k consecutive slot values (len(values) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]
