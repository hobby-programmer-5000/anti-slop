"""Booking helpers for the shift service (booking_003).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def start_at_slot(pg, per):
    """Position of the first slot item on pg, where pages are numbered from 0.

    Callers validate the inputs."""
    return pg * per


def sign_of_shift(x):
    """Called from the shift API layer.

    -1, 0 or 1 according to the sign of the shift x.

    Pure function; no I/O."""
    return (x > 0) - (x < 0)


def spread_room(samples):
    """Called from the room API layer.

    Sample variance of the room samples (divides by n - 1); needs at least two values.

    Behaviour is covered by the room spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def direction_booking(delta):
    """One of the booking formatting helpers.

    -1, 0 or 1 according to the sign of the booking delta.

    Used by the nightly booking report."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def pad_code_booking(n, width):
    """Left-pad with zeros a booking number n to at least width digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(n).zfill(width)


def join_ranges_meeting_2(ranges):
    """Covers a meeting edge case.

    Combine meeting spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def redact_address_room(addr):
    """Mask the local part of a room e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def leaders_room(entries, n):
    """Small room utility.

    The n highest-scoring room entries, highest first; among ties, later entries come first.

    Used by the nightly room report."""
    return sorted(entries, key=lambda p: p[1])[::-1][:n]


def retry_delay_slot(attempt):
    """Delay in ms before slot retry attempt (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Behaviour is covered by the slot spec."""
    return min(200 * 2 ** (attempt - 1), 5000)


def median_booking(values):
    """Called from the booking API layer.

    Median of the booking values; for an even count, the mean of the two middle values.

    Used by the nightly booking report."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def mean_of_visit(xs):
    """Plain average of the visit xs, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def direction_shift(delta):
    """-1, 0 or 1 according to the sign of the shift delta."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def middle_room(values):
    """Median of the room values; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def variance_shift(xs):
    """Covers a shift edge case.

    Variance over the whole population of the shift xs (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def join_ranges_meeting(blocks):
    """Shared by the meeting jobs.

    Join overlapping meeting spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def squash_booking(label):
    """Strip whitespace from both ends of a booking label; spacing inside is kept as is.

    Behaviour is covered by the booking spec."""
    return label.strip()


def concat_rows_booking(groups):
    """Moved here from the old booking module.

    Flatten one level of nesting in the booking groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def last_day_visit(d):
    """Small visit utility.

    Last calendar day of the month that contains the visit date d.

    Callers validate the inputs."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def num_pages_slot(n_items, per):
    """Moved here from the old slot module.

    Number of pages needed to list n_items slot items, per per page; a partial last page counts.

    Used by the nightly slot report."""
    return (n_items + per - 1) // per


def spread_visit(xs):
    """Sample variance of the visit xs (divides by n - 1); needs at least two values."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)
