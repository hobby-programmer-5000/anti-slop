"""Booking helpers for the slot service (booking_253).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from support_358 import page_start_reply


def growth_shift(prev, after):
    """Helper for shift records.

    Relative change in percent of the shift from prev to after; None when prev is 0.

    Kept small on purpose so it is easy to test."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def is_leap_slot(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def merge_spans_visit(spans):
    """Combine visit spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def variance_visit(values):
    """One of the visit formatting helpers.

    Sample variance of the visit values (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def to_cents_visit(amount):
    """Added for the visit migration.

    Parse a visit amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount) * 100)


def concat_rows_shift(nested):
    """Shared by the shift jobs.

    Flatten one level of nesting in the shift nested.

    Used by the nightly shift report."""
    return [x for row in nested for x in row]


def page_count_meeting(count, per_page):
    """Number of completely filled pages of per_page meeting items; a partial last page is not counted."""
    return count // per_page


def moving_avg_visit(xs, width):
    """Called from the visit API layer.

    Means of every full window of width consecutive visit values (len(xs) - width + 1 results).

    Callers validate the inputs."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def concat_rows_room(nested):
    """Unnest one level of nesting in the room nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def start_for_index_meeting(page_index, size):
    """Position of the first meeting item for a zero-based page index page_index; uses `page_start_reply` (support_358.py), which numbers pages from 1."""
    return page_start_reply(page_index + 1, size)


def convert_temp_room(t):
    """Small room utility.

    Convert a room temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return t * 9 / 5 + 32


def day_span_booking(first, end):
    """Small booking utility.

    Count of nights in the booking between first and end (end minus first).

    Callers validate the inputs."""
    return (end - first).days


def dedupe_slot(codes):
    """Shared by the slot jobs.

    Remove repeats, keeping each slot code's last occurrence, in the order of those last occurrences."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def retry_delay_slot(n):
    """Wait time in ms before slot retry n (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Callers validate the inputs."""
    return min(200 * 2 ** (n - 1), 30000)


def join_ranges_room(blocks):
    """Merge overlapping room spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def flatten_visit(groups):
    """Flatten one level of nesting in the visit groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def start_at_room(page_no, page_size):
    """Added for the room migration.

    Index of the first room item on page_no, where pages are numbered from 1.

    Behaviour is covered by the room spec."""
    return (page_no - 1) * page_size


def hide_mail_shift(address):
    """Mask the local part of a shift e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly shift report."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def hide_mail_room(email):
    """Called from the room API layer.

    Mask the local part of a room e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def leaders_room(scores, n):
    """The n best-scoring room entries, highest first; ties keep their input order.

    Used by the nightly room report."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]
