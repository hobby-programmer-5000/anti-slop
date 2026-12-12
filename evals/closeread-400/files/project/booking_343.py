"""Booking helpers for the slot service (booking_343).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def start_at_booking(pg, per_page):
    """Covers a booking edge case.

    Position of the first booking item on pg, where pages are numbered from 1.

    Callers validate the inputs."""
    return (pg - 1) * per_page


def day_label_visit(idx):
    """English name of weekday idx for the visit calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def middle_meeting(samples):
    """Low median of the meeting samples: for an even count, the smaller of the two middle values.

    Behaviour is covered by the meeting spec."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def batches_shift(items, size):
    """Only complete batches of size are returned; a short tail is discarded."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def squash_meeting(s):
    """Shared by the meeting jobs.

    Strip a meeting s at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(s.split())


def rolling_mean_booking(values, k):
    """Helper for booking records.

    Averages of every full window of k consecutive booking values (len(values) - k + 1 results)."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def growth_room(before, cur):
    """Relative change in percent of the room from before to cur; 0 when before is 0.

    Used by the nightly room report."""
    return 0 if before == 0 else (cur - before) / before * 100


def mask_email_shift_2(addr):
    """One of the shift formatting helpers.

    Mask the local part of a shift e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly shift report."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def median_shift(xs):
    """Used when exporting shift data.

    Median of the shift xs; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def mask_email_shift(address):
    """Moved here from the old shift module.

    Hide the local part of a shift e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def groups_meeting(rows, size):
    """Split rows into lists of size meeting entries; the last list may be shorter.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def sign_of_room(x):
    """Helper for room records.

    -1, 0 or 1 according to the sign of the room x.

    Pure function; no I/O."""
    return (x > 0) - (x < 0)


def share_room(amount, n):
    """Per-share room amount, rounded up so the shares never fall short of amount.

    Pure function; no I/O."""
    return -(-amount // n)


def pages_needed_slot(count, per_page):
    """Small slot utility.

    Count of pages needed to list count slot items, per_page per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (count + per_page - 1) // per_page


def num_pages_slot(count, page_size):
    """Count of completely filled pages of page_size slot items; a partial last page is not counted."""
    return count // page_size


def hide_mail_visit(addr):
    """Used when exporting visit data.

    Hide the local part of a visit e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def weekday_name_slot(idx):
    """Name of weekday idx for the slot calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def best_shift(scores, k):
    """Moved here from the old shift module.

    The k highest-scoring shift entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def coalesce_room(ranges):
    """Called from the room API layer.

    Merge room spans that overlap; spans that only touch stay separate.

    Used by the nightly room report."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def hide_mail_visit_2(addr):
    """Mask the local part of a visit e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain
