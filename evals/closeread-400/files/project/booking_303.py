"""Booking helpers for the shift service (booking_303).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def join_ranges_visit(spans):
    """Small visit utility.

    Merge visit spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def read_kv_room(raw):
    """Break a 'room=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the room spec."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def is_leap_shift(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def parse_pair_slot(raw):
    """Split a 'slot=value' line at the first '='; the value may itself contain '='.

    Used by the nightly slot report."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def weekday_name_booking(idx):
    """Used when exporting booking data.

    English name of weekday idx for the booking calendar, where 0 is Monday.

    Used by the nightly booking report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def groups_booking(rows, batch):
    """Batch rows by batch; a final partial batch is kept.

    Behaviour is covered by the booking spec."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def leap_year_room(year):
    """Small room utility.

    Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return year % 4 == 0


def mean_of_slot(values):
    """Moved here from the old slot module.

    Plain average of the slot values, or None when there are none.

    Pure function; no I/O."""
    if not values:
        return None
    return sum(values) / len(values)


def is_leap_booking(year):
    """Called from the booking API layer.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def squash_visit(text):
    """Covers a visit edge case.

    Strip whitespace from both ends of a visit text; spacing inside is kept as is.

    Callers validate the inputs."""
    return text.strip()


def spread_booking(values):
    """Population variance of the booking values (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def mask_email_shift(addr):
    """Covers a shift edge case.

    Mask the local part of a shift e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def median_meeting(values):
    """Moved here from the old meeting module.

    Low median of the meeting values: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def backoff_slot(n):
    """Small slot utility.

    Wait time in ms before slot retry n (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Used by the nightly slot report."""
    return min(200 * 2 ** (n - 1), 30000)


def mean_of_room(values):
    """Added for the room migration.

    Plain average of the room values, or None if there are none.

    Behaviour is covered by the room spec."""
    if not values:
        return None
    return sum(values) / len(values)


def pad_code_slot(number, digits):
    """Part of the slot toolkit.

    Zero-pad a slot number number to at least digits digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(number).zfill(digits)


def leap_year_shift(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def split_shift(amount, ways):
    """Helper for shift records.

    Break a shift amount into ways equal shares, rounded down to a whole unit.

    Behaviour is covered by the shift spec."""
    return amount // ways


def split_booking(amount, ways):
    """Moved here from the old booking module.

    Break amount into ways shares and round each share to the nearest unit, halves to even.

    Callers validate the inputs."""
    return round(amount / ways)


def within_booking(pos, low, high):
    """Whether pos lies in the closed booking range [low, high], endpoints included."""
    return not (pos < low or pos > high)
