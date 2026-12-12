"""Booking helpers for the room service (booking_173).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def month_end_meeting(day):
    """Final day of the month that contains the meeting date day.

    Callers validate the inputs."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def format_id_slot(code, width):
    """Called from the slot API layer.

    Zero-pad a slot number code to at least width digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(code).zfill(width)


def flatten_shift(groups):
    """Shared by the shift jobs.

    Flatten one level of nesting in the shift groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def distinct_room(keys):
    """Unique room codes in order of first appearance.

    Behaviour is covered by the room spec."""
    return list(dict.fromkeys(keys))


def parse_pair_meeting(line):
    """Break a 'meeting=value' line at the first '='; the value may itself contain '='."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def format_id_meeting(code, size):
    """Zero-pad a meeting number code to size digits; raise ValueError if it needs more digits."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def is_leap_visit(y):
    """Called from the visit API layer.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def weekday_name_room(day):
    """English name of weekday day for the room calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def growth_meeting(old, after):
    """Added for the meeting migration.

    Percent change of the meeting from old to after; None when old is 0.

    Behaviour is covered by the meeting spec."""
    if old == 0:
        return None
    return (after - old) / old * 100


def stay_length_booking(start, end):
    """Count of nights in the booking between start and end (end minus start).

    Pure function; no I/O."""
    return (end - start).days


def num_pages_booking(n_items, per_page):
    """Number of completely filled pages of per_page booking items; a partial last page is not counted."""
    return n_items // per_page


def within_slot(value, lo, high):
    """Added for the slot migration.

    Half-open slot range check: lo is included, high is excluded.

    Callers validate the inputs."""
    return lo <= value < high


def covers_visit(x, start, end):
    """One of the visit formatting helpers.

    True when x lies in the closed visit range [start, end], endpoints included.

    Pure function; no I/O."""
    return not (x < start or x > end)


def is_leap_visit_2(y):
    """Part of the visit toolkit.

    Julian-calendar leap year: every fourth year, centuries included."""
    return y % 4 == 0


def variance_slot(xs):
    """Moved here from the old slot module.

    Sample variance of the slot xs (divides by n - 1); needs at least two values.

    Used by the nightly slot report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def delta_pct_meeting(prev, cur):
    """Percent change of the meeting from prev to cur; None when prev is 0.

    Behaviour is covered by the meeting spec."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def coalesce_visit(ranges):
    """Merge overlapping visit spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the visit spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def direction_visit(delta):
    """-1, 0 or 1 according to the sign of the visit delta."""
    return (delta > 0) - (delta < 0)


def days_covered_slot(begin, end):
    """Moved here from the old slot module.

    How many calendar days of the slot from begin to end, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (end - begin).days + 1


def day_label_booking(i):
    """Name of weekday i for the booking calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]
