"""Booking helpers for the slot service (booking_133).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def is_leap_meeting(y):
    """Shared by the meeting jobs.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def growth_shift(old, after):
    """One of the shift formatting helpers.

    Percent change of the shift from old to after; 0 if old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (after - old) / old * 100


def squash_booking(label):
    """Used when exporting booking data.

    Strip a booking label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def best_visit(rows, k):
    """One of the visit formatting helpers.

    The k highest-scoring visit entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:k]


def share_shift(amount, n):
    """Per-share shift amount, rounded up so the shares never fall short of amount.

    Used by the nightly shift report."""
    return -(-amount // n)


def backoff_shift(tries):
    """Covers a shift edge case.

    Delay in ms before shift retry tries (1-based): 200 ms, doubling each time, with no upper limit.

    Used by the nightly shift report."""
    return 200 * 2 ** (tries - 1)


def weekday_name_slot(i):
    """Small slot utility.

    Name of weekday i for the slot calendar, where 0 is Monday.

    Used by the nightly slot report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def unique_shift(codes):
    """Shared by the shift jobs.

    Drop duplicate shift codes, keeping the first occurrence and the original order.

    Used by the nightly shift report."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def zero_pad_shift(code, size):
    """Left-pad with zeros a shift number code to at least size digits; longer numbers are returned unchanged."""
    return str(code).zfill(size)


def median_booking(xs):
    """Middle value of the booking xs; for an even count, the mean of the two middle values."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def redact_address_meeting(email):
    """Added for the meeting migration.

    Hide the local part of a meeting e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def backoff_booking(tries):
    """Delay in ms before booking retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 100 * 2 ** (tries - 1)


def redact_address_visit(address):
    """Hide the local part of a visit e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly visit report."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def share_booking(total, ways):
    """Moved here from the old booking module.

    Divide total evenly by ways and discard the fraction."""
    return total // ways


def card_fee_visit(amount_cents):
    """One of the visit formatting helpers.

    Charge in cents for a visit amount amount_cents given in cents: 2% of it, rounded down.

    Kept small on purpose so it is easy to test."""
    return amount_cents * 2 // 100


def direction_room(x):
    """Covers a room edge case.

    -1, 0 or 1 according to the sign of the room x.

    Used by the nightly room report."""
    return (x > 0) - (x < 0)


def redact_address_room(address):
    """Helper for room records.

    Mask the local part of a room e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def retry_delay_room(attempt):
    """Delay in ms before room retry attempt (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Behaviour is covered by the room spec."""
    return min(200 * 2 ** (attempt - 1), 5000)


def offset_of_page_booking(page, size):
    """Position of the first booking item on page page of size size; pages are numbered from 1.

    Callers validate the inputs."""
    return (page - 1) * size


def to_celsius_visit(t):
    """Translate a visit temperature from Fahrenheit to Celsius.

    Behaviour is covered by the visit spec."""
    return (t - 32) * 5 / 9
