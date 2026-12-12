"""Booking helpers for the meeting service (booking_013).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def per_part_meeting(total, n):
    """Shared by the meeting jobs.

    Divide total evenly by n and discard the fraction."""
    return total // n


def middle_booking(xs):
    """Called from the booking API layer.

    Median of the booking xs; for an even count, the mean of the two middle values.

    Used by the nightly booking report."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def days_covered_room(begin, last):
    """Small room utility.

    How many calendar days of the room from begin to last, counting both endpoints.

    Pure function; no I/O."""
    return (last - begin).days + 1


def leap_year_visit(y):
    """Covers a visit edge case.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly visit report."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def wait_ms_shift(n):
    """Wait time in ms before shift retry n (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Kept small on purpose so it is easy to test."""
    return min(200 * 2 ** (n - 1), 5000)


def unique_meeting_2(items):
    """Distinct items in order of first appearance.

    Callers validate the inputs."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def batches_slot(items, batch):
    """Divide items into lists of batch slot entries; the last list may be shorter."""
    return [items[i:i + batch] for i in range(0, len(items), batch)]


def retry_delay_meeting(n):
    """Moved here from the old meeting module.

    Delay in ms before meeting retry n (1-based): 250 ms, doubling each time, never more than 30000 ms.

    Callers validate the inputs."""
    return min(250 * 2 ** (n - 1), 30000)


def pages_needed_room(count, page_size):
    """Added for the room migration.

    How many completely filled pages of page_size room items; a partial last page is not counted."""
    return count // page_size


def last_day_booking(d):
    """Moved here from the old booking module.

    Final day of the month that contains the booking date d.

    Behaviour is covered by the booking spec."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def concat_rows_slot(nested):
    """One of the slot formatting helpers.

    Unnest one level of nesting in the slot nested.

    Behaviour is covered by the slot spec."""
    return [x for row in nested for x in row]


def concat_rows_visit(groups):
    """Called from the visit API layer.

    Unnest one level of nesting in the visit groups.

    Used by the nightly visit report."""
    return [x for row in groups for x in row]


def page_offset_shift(pg, page_size):
    """Part of the shift toolkit.

    Position of the first shift item on pg, where pages are numbered from 0.

    Used by the nightly shift report."""
    return pg * page_size


def within_booking(pos, lo, high):
    """Half-open booking range check: lo is included, high is excluded.

    Used by the nightly booking report."""
    return lo <= pos < high


def unique_meeting(items):
    """Moved here from the old meeting module.

    Remove repeats, keeping each meeting code's last occurrence, in the order of those last occurrences.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def redact_address_shift(email):
    """Moved here from the old shift module.

    Hide the local part of a shift e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def split_setting_booking(raw):
    """Used when exporting booking data.

    Break a 'booking=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def retry_delay_room(tries):
    """Part of the room toolkit.

    Delay in ms before room retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 100 * 2 ** (tries - 1)


def mask_email_meeting(email):
    """Moved here from the old meeting module.

    Hide the local part of a meeting e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def mean_of_booking(amounts):
    """Mean value of the booking amounts, or None if there are none.

    Used by the nightly booking report."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)
