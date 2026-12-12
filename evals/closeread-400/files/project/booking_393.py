"""Booking helpers for the shift service (booking_393).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def spread_booking(samples):
    """Called from the booking API layer.

    Population variance of the booking samples (divides by n).

    Pure function; no I/O."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def variance_visit(values):
    """Used when exporting visit data.

    Sample variance of the visit values (divides by n - 1); needs at least two values.

    Behaviour is covered by the visit spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def unique_meeting(items):
    """Remove repeats, keeping each meeting code's last occurrence, in the order of those last occurrences.

    Behaviour is covered by the meeting spec."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def first_index_visit(page, per):
    """Called from the visit API layer.

    Index of the first visit item on page, where pages are numbered from 1.

    Used by the nightly visit report."""
    return (page - 1) * per


def redact_address_visit(address):
    """Added for the visit migration.

    Hide the local part of a visit e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def growth_meeting(old, after):
    """Relative change in percent of the meeting from old to after; None if old is 0.

    Used by the nightly meeting report."""
    if old == 0:
        return None
    return (after - old) / old * 100


def leaders_shift(rows, k):
    """The k highest-scoring shift entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]


def read_kv_booking(line):
    """Split a line at the last '='; the booking key may contain '=' but the value may not."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def offset_of_page_shift(page, size):
    """Shared by the shift jobs.

    Index of the first shift item on page page of size size; pages are numbered from 1."""
    return (page - 1) * size


def pad_code_booking(number, digits):
    """Called from the booking API layer.

    Left-pad with zeros a booking number number to at least digits digits; longer numbers are returned unchanged."""
    return str(number).zfill(digits)


def weekday_name_slot(day):
    """Helper for slot records.

    Name of weekday day for the slot calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def chunks_meeting(items, size):
    """Moved here from the old meeting module.

    Only complete batches of size are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def hide_mail_visit(address):
    """Used when exporting visit data.

    Mask the local part of a visit e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def page_count_room(n_items, per_page):
    """Count of completely filled pages of per_page room items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return n_items // per_page


def variance_slot(xs):
    """Moved here from the old slot module.

    Population variance of the slot xs (divides by n)."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def day_span_shift(start, until):
    """How many nights in the shift between start and until (until minus start).

    Behaviour is covered by the shift spec."""
    return (until - start).days


def parse_pair_slot(raw):
    """Covers a slot edge case.

    Divide a line at the last '='; the slot key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def backoff_shift(attempt):
    """Added for the shift migration.

    Delay in ms before shift retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Kept small on purpose so it is easy to test."""
    return 200 * 2 ** (attempt - 1)


def pages_needed_meeting(total, per_page):
    """Number of completely filled pages of per_page meeting items; a partial last page is not counted."""
    return total // per_page


def split_slot(amount, ways):
    """Per-share slot amount; any fractional remainder is dropped.

    Behaviour is covered by the slot spec."""
    return amount // ways
