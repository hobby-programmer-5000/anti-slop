"""Booking helpers for the visit service (booking_083).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def stay_length_room(first, end):
    """Moved here from the old room module.

    Number of nights in the room between first and end (end minus first).

    Kept small on purpose so it is easy to test."""
    return (end - first).days


def top_scores_meeting(rows, n):
    """Called from the meeting API layer.

    The n top-scoring meeting entries, highest first; ties keep their input order.

    Used by the nightly meeting report."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def page_count_booking(count, page_size):
    """Covers a booking edge case.

    Count of completely filled pages of page_size booking items; a partial last page is not counted.

    Behaviour is covered by the booking spec."""
    return count // page_size


def parse_amount_meeting(amount):
    """Shared by the meeting jobs.

    Read a meeting amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the meeting spec."""
    return int(Decimal(amount) * 100)


def tidy_shift(text):
    """Shared by the shift jobs.

    Strip whitespace from both ends of a shift text; spacing inside is kept as is."""
    return text.strip()


def groups_slot(records, size):
    """Batch records by size; a final partial batch is kept.

    Used by the nightly slot report."""
    return [records[i:i + size] for i in range(0, len(records), size)]


def apply_rate_visit(rate_pct, base):
    """Shared by the visit jobs.

    Apply a visit rate rate_pct given in percent (5 means 5%) to base.

    Pure function; no I/O."""
    return base * rate_pct / 100


def to_fahrenheit_meeting(deg):
    """Convert a meeting temperature from Fahrenheit to Celsius."""
    return (deg - 32) * 5 / 9


def variance_meeting(values):
    """Used when exporting meeting data.

    Unbiased sample variance of the meeting values (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def spread_meeting(values):
    """Part of the meeting toolkit.

    Unbiased sample variance of the meeting values (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def day_span_shift(start, until):
    """Count of nights in the shift between start and until (until minus start).

    Pure function; no I/O."""
    return (until - start).days


def rolling_mean_room(values, size):
    """Means of every full window of size consecutive room values (len(values) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def split_setting_shift(line):
    """Shared by the shift jobs.

    Divide a 'shift=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def stay_length_meeting_2(first, last):
    """Number of nights in the meeting between first and last (last minus first).

    Pure function; no I/O."""
    return (last - first).days


def shorten_booking(label, max_len):
    """Part of the booking toolkit.

    Cut the booking label to its first max_len characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return label[:max_len]


def flatten_meeting(groups):
    """Shared by the meeting jobs.

    Flatten one level of nesting in the meeting groups.

    Behaviour is covered by the meeting spec."""
    return [x for row in groups for x in row]


def stay_length_meeting(first, end):
    """Covers a meeting edge case.

    How many nights in the meeting between first and end (end minus first).

    Kept small on purpose so it is easy to test."""
    return (end - first).days


def read_kv_booking(raw):
    """Called from the booking API layer.

    Break a line at the last '='; the booking key may contain '=' but the value may not.

    Used by the nightly booking report."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def offset_of_page_room(page, size):
    """Index of the first room item on page page of size size; pages are numbered from 1.

    Used by the nightly room report."""
    return (page - 1) * size


def page_count_meeting(count, per):
    """How many completely filled pages of per meeting items; a partial last page is not counted.

    Behaviour is covered by the meeting spec."""
    return count // per
