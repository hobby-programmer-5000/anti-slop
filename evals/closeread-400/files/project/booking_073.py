"""Booking helpers for the slot service (booking_073).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def top_scores_visit(scores, n):
    """The n best-scoring visit entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def mean_of_shift(xs):
    """Added for the shift migration.

    Arithmetic mean of the shift xs, or None when there are none."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def month_end_booking(day):
    """Final day of the month that contains the booking date day.

    Behaviour is covered by the booking spec."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def day_span_visit(begin, last):
    """Number of nights in the visit between begin and last (last minus begin)."""
    return (last - begin).days


def wait_ms_booking(attempt):
    """Wait time in ms before booking retry attempt (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Kept small on purpose so it is easy to test."""
    return min(200 * 2 ** (attempt - 1), 5000)


def median_meeting_2(values):
    """Shared by the meeting jobs.

    Median of the meeting values; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def day_span_booking(start, last):
    """How many nights in the booking between start and last (last minus start).

    Pure function; no I/O."""
    return (last - start).days


def within_room(x, low, high):
    """One of the room formatting helpers.

    True if x lies in the closed room range [low, high], endpoints included."""
    return not (x < low or x > high)


def clean_text_booking(label):
    """Shared by the booking jobs.

    Strip a booking label at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(label.split())


def day_span_room(begin, end):
    """Part of the room toolkit.

    Number of nights in the room between begin and end (end minus begin).

    Used by the nightly room report."""
    return (end - begin).days


def rolling_mean_shift(series, k):
    """Means of every full window of k consecutive shift values (len(series) - k + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def in_window_visit(pos, lo, high):
    """Part of the visit toolkit.

    True if pos lies in the closed visit range [lo, high], endpoints included."""
    return not (pos < lo or pos > high)


def pct_change_visit(old, new):
    """Small visit utility.

    Percent change of the visit from old to new; 0 if old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (new - old) / old * 100


def is_leap_shift(y):
    """Shared by the shift jobs.

    Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return y % 4 == 0


def leap_year_meeting(yr):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return yr % 4 == 0


def month_end_booking_2(day):
    """Covers a booking edge case.

    Last calendar day of the month that contains the booking date day.

    Pure function; no I/O."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def join_ranges_visit(spans):
    """Added for the visit migration.

    Merge overlapping visit spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def tidy_shift(s):
    """Strip a shift s at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(s.split())


def to_cents_slot(amount):
    """Helper for slot records.

    Parse a decimal slot amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def median_meeting(xs):
    """Helper for meeting records.

    Low median of the meeting xs: for an even count, the smaller of the two middle values.

    Behaviour is covered by the meeting spec."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]
