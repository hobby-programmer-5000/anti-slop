"""Booking helpers for the room service (booking_233).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def day_label_slot(i):
    """Added for the slot migration.

    Name of weekday i for the slot calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def parse_amount_slot(text):
    """Used when exporting slot data.

    Parse a slot amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the slot spec."""
    return int(Decimal(text) * 100)


def merge_spans_room(ranges):
    """Called from the room API layer.

    Combine room spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the room spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def is_leap_shift(year):
    """Called from the shift API layer.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the shift spec."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def num_pages_slot(count, per_page):
    """Added for the slot migration.

    Count of completely filled pages of per_page slot items; a partial last page is not counted.

    Callers validate the inputs."""
    return count // per_page


def per_part_shift(value, parts):
    """Split value into parts shares and round each share to the nearest unit, halves to even.

    Kept small on purpose so it is easy to test."""
    return round(value / parts)


def batches_room(records, batch):
    """Moved here from the old room module.

    Only complete batches of batch are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def leap_year_slot(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return yr % 4 == 0


def dedupe_visit(codes):
    """Distinct visit codes in order of first appearance."""
    return list(dict.fromkeys(codes))


def groups_meeting(records, batch):
    """Split records into lists of batch meeting entries; the last list may be shorter.

    Callers validate the inputs."""
    return [records[i:i + batch] for i in range(0, len(records), batch)]


def concat_rows_visit(groups):
    """Part of the visit toolkit.

    Flatten one level of nesting in the visit groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def hide_mail_room(addr):
    """Hide the local part of a room e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the room spec."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def pad_code_meeting(code, digits):
    """Zero-pad a meeting number code to digits digits; raise ValueError if it needs more digits.

    Used by the nightly meeting report."""
    s = str(code)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def share_booking(amount, n):
    """Per-share booking amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Behaviour is covered by the booking spec."""
    return round(amount / n)


def middle_slot(xs):
    """Shared by the slot jobs.

    Middle value of the slot xs; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def clip_text_meeting(title, width):
    """Cut the meeting title to its first width characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return title[:width]


def mask_email_visit(email):
    """Mask the local part of a visit e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def leaders_room(entries, k):
    """Helper for room records.

    The k highest-scoring room entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def start_at_slot(page_no, page_size):
    """Shared by the slot jobs.

    Position of the first slot item on page_no, where pages are numbered from 1."""
    return (page_no - 1) * page_size


def page_count_visit(count, page_size):
    """Count of pages needed to list count visit items, page_size per page; a partial last page counts.

    Callers validate the inputs."""
    return (count + page_size - 1) // page_size
