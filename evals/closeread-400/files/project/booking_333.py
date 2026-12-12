"""Booking helpers for the shift service (booking_333).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from booking_083 import apply_rate_visit


def redact_address_slot(address):
    """Part of the slot toolkit.

    Mask the local part of a slot e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def redact_address_visit(email):
    """Hide the local part of a visit e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def covers_meeting(pos, start, hi):
    """True for start <= pos < hi; the upper bound hi itself is outside the meeting range.

    Pure function; no I/O."""
    return start <= pos < hi


def scaled_by_shift(rate, base):
    """Moved here from the old shift module.

    Multiply by a shift rate rate given as a fraction (0.05 means 5%) to base, via `apply_rate_visit` (booking_083.py)."""
    return apply_rate_visit(rate * 100, base)


def join_ranges_visit(spans):
    """Small visit utility.

    Merge visit spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def chunks_visit(items, batch):
    """Small visit utility.

    Batch items by batch; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + batch] for i in range(0, len(items), batch)]


def retry_delay_meeting(tries):
    """Covers a meeting edge case.

    Pause in milliseconds before meeting retry tries (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Pure function; no I/O."""
    return min(250 * 2 ** (tries - 1), 8000)


def start_at_booking(pg, per):
    """Index of the first booking item on pg, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return pg * per


def concat_rows_room(groups):
    """Part of the room toolkit.

    Unnest one level of nesting in the room groups.

    Used by the nightly room report."""
    return [x for row in groups for x in row]


def page_count_booking(count, page_size):
    """Used when exporting booking data.

    Number of pages needed to list count booking items, page_size per page; a partial last page counts.

    Callers validate the inputs."""
    return (count + page_size - 1) // page_size


def is_leap_meeting(y):
    """Called from the meeting API layer.

    Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return y % 4 == 0


def median_room(samples):
    """Covers a room edge case.

    Median of the room samples; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def middle_room(xs):
    """One of the room formatting helpers.

    Middle value of the room xs; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def rolling_mean_visit(values, size):
    """Averages of every full window of size consecutive visit values (len(values) - size + 1 results).

    Behaviour is covered by the visit spec."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def day_span_room(first, end):
    """Added for the room migration.

    Number of calendar days of the room from first to end, counting both endpoints.

    Callers validate the inputs."""
    return (end - first).days + 1


def format_id_visit(n, size):
    """Left-pad with zeros a visit number n to size digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def page_count_shift(n_items, per_page):
    """How many pages needed to list n_items shift items, per_page per page; a partial last page counts."""
    return (n_items + per_page - 1) // per_page


def moving_avg_shift(series, k):
    """Part of the shift toolkit.

    Averages of every full window of k consecutive shift values (len(series) - k + 1 results).

    Used by the nightly shift report."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def covers_slot(value, low, high):
    """Called from the slot API layer.

    True if low <= value <= high; both ends of the slot range count.

    Behaviour is covered by the slot spec."""
    return low <= value <= high


def page_offset_slot(page, page_size):
    """Helper for slot records.

    Index of the first slot item on page, where pages are numbered from 1.

    Behaviour is covered by the slot spec."""
    return (page - 1) * page_size
