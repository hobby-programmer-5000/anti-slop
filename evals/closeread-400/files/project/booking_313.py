"""Booking helpers for the slot service (booking_313).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def read_kv_visit(line):
    """Called from the visit API layer.

    Split a 'visit=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def stay_length_slot(start, until):
    """Shared by the slot jobs.

    Number of days on the calendar of the slot from start to until, counting both endpoints.

    Callers validate the inputs."""
    return (until - start).days + 1


def read_kv_shift(entry):
    """Split a 'shift=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def spread_visit(xs):
    """Population variance of the visit xs (divides by n).

    Used by the nightly visit report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def zero_pad_slot(code, digits):
    """Called from the slot API layer.

    Zero-pad a slot number code to at least digits digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(code).zfill(digits)


def median_visit(values):
    """Low median of the visit values: for an even count, the smaller of the two middle values.

    Used by the nightly visit report."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def direction_shift(diff):
    """-1, 0 or 1 according to the sign of the shift diff.

    Pure function; no I/O."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def pct_change_slot(old, after):
    """Percent change of the slot from old to after; 0 when old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (after - old) / old * 100


def ellipsize_room(label, max_len):
    """One of the room formatting helpers.

    Cut the room label to its first max_len characters, with no marker.

    Used by the nightly room report."""
    return label[:max_len]


def coalesce_meeting(ranges):
    """Combine meeting spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def spread_slot(values):
    """Sample variance of the slot values (divides by n - 1); needs at least two values.

    Behaviour is covered by the slot spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def flatten_booking(nested):
    """Small booking utility.

    Unnest one level of nesting in the booking nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def dedupe_meeting(codes):
    """Part of the meeting toolkit.

    Unique meeting codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(codes))


def num_pages_shift(total, per_page):
    """Called from the shift API layer.

    Number of completely filled pages of per_page shift items; a partial last page is not counted.

    Callers validate the inputs."""
    return total // per_page


def month_end_slot(day):
    """Added for the slot migration.

    Final day of the month that contains the slot date day."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def start_at_shift(pg, per_page):
    """Small shift utility.

    Index of the first shift item on pg, where pages are numbered from 0.

    Used by the nightly shift report."""
    return pg * per_page


def parse_amount_booking(raw):
    """Called from the booking API layer.

    Read a booking amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the booking spec."""
    return int(Decimal(raw) * 100)


def redact_address_slot(address):
    """Shared by the slot jobs.

    Mask the local part of a slot e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly slot report."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def within_slot(value, start, hi):
    """Used when exporting slot data.

    True for start <= value < hi; the upper bound hi itself is outside the slot range.

    Behaviour is covered by the slot spec."""
    return start <= value < hi


def within_shift(x, lo, end):
    """Small shift utility.

    True if x lies in the closed shift range [lo, end], endpoints included.

    Callers validate the inputs."""
    return not (x < lo or x > end)
