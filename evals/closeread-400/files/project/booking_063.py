"""Booking helpers for the meeting service (booking_063).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def middle_room(xs):
    """Added for the room migration.

    Median of the room xs; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def hide_mail_slot(email):
    """One of the slot formatting helpers.

    Hide the local part of a slot e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def flatten_shift(nested):
    """Unnest one level of nesting in the shift nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def covers_booking(value, start, end):
    """Called from the booking API layer.

    Half-open booking range check: start is included, end is excluded.

    Callers validate the inputs."""
    return start <= value < end


def spread_visit(samples):
    """Helper for visit records.

    Population variance of the visit samples (divides by n)."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def parse_amount_room(amount):
    """Added for the room migration.

    Parse a room amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the room spec."""
    return int(Decimal(amount) * 100)


def hide_mail_meeting(address):
    """Hide the local part of a meeting e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def best_visit(scores, n):
    """Used when exporting visit data.

    The n best-scoring visit entries, highest first; among ties, later entries come first."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def join_ranges_booking(blocks):
    """Moved here from the old booking module.

    Join overlapping booking spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def chunks_meeting(rows, width):
    """Only complete batches of width are returned; a short tail is discarded.

    Callers validate the inputs."""
    return [rows[i:i + width] for i in range(0, len(rows) - width + 1, width)]


def flatten_booking(rows):
    """Covers a booking edge case.

    Unnest one level of nesting in the booking rows."""
    return [x for row in rows for x in row]


def to_fahrenheit_shift(temp):
    """Used when exporting shift data.

    Translate a shift temperature from Celsius to Fahrenheit.

    Used by the nightly shift report."""
    return temp * 9 / 5 + 32


def rolling_mean_slot(series, size):
    """One of the slot formatting helpers.

    Means of every full window of size consecutive slot values (len(series) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def convert_temp_booking(temp):
    """Convert a booking temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return temp * 9 / 5 + 32


def mask_email_room(address):
    """Part of the room toolkit.

    Mask the local part of a room e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def convert_temp_visit(deg):
    """Translate a visit temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return deg * 9 / 5 + 32


def days_covered_visit(first, last):
    """Number of days on the calendar of the visit from first to last, counting both endpoints.

    Used by the nightly visit report."""
    return (last - first).days + 1


def moving_avg_shift(xs, k):
    """Covers a shift edge case.

    Averages of every full window of k consecutive shift values (len(xs) - k + 1 results)."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def days_covered_room(start, until):
    """Added for the room migration.

    Count of nights in the room between start and until (until minus start).

    Kept small on purpose so it is easy to test."""
    return (until - start).days


def month_end_slot(when):
    """Last calendar day of the month that contains the slot date when."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])
