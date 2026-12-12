"""Constant-offset time zone helpers.

Everything here works with naive datetimes and integer UTC offsets expressed in minutes east of
UTC (UTC+05:30 is 330, UTC-03:30 is -210). No daylight-saving rules or zone names are involved;
an offset is simply a constant added to or subtracted from a naive UTC timestamp. Valid offsets
run from -720 (UTC-12:00) to 840 (UTC+14:00) inclusive.
"""
import re
from datetime import datetime, timedelta

MIN_OFFSET = -720
MAX_OFFSET = 840

_OFFSET_RE = re.compile(r"^([+-])(\d{2})(?::?(\d{2}))?$")


def _check_offset(offset_minutes):
    if isinstance(offset_minutes, bool) or not isinstance(offset_minutes, int):
        raise TypeError("offset must be an int number of minutes")
    if offset_minutes < MIN_OFFSET or offset_minutes > MAX_OFFSET:
        raise ValueError("offset out of range")


def _check_naive(value):
    if value.tzinfo is not None:
        raise ValueError("datetime must be naive")


def to_local(utc: datetime, offset_minutes: int) -> datetime:
    """Shift a naive UTC datetime to local time and return a naive datetime.

    offset_minutes is in minutes (not hours) east of UTC, so 330 means UTC+05:30 and -210 means
    UTC-03:30. Valid range is -720..840 inclusive. Raises TypeError if offset_minutes is not an
    int (bool counts as not an int) and ValueError if it is out of range or if utc is aware.
    """
    _check_offset(offset_minutes)
    _check_naive(utc)
    return utc + timedelta(minutes=offset_minutes)


def to_utc(local: datetime, offset_minutes: int) -> datetime:
    """Inverse of to_local: convert a naive local datetime to naive UTC.

    offset_minutes has the same meaning and validation as in to_local, so
    to_utc(to_local(x, k), k) == x for every valid k.
    """
    _check_offset(offset_minutes)
    _check_naive(local)
    return local - timedelta(minutes=offset_minutes)


def format_offset(offset_minutes: int) -> str:
    """Render an offset as '+HH:MM' or '-HH:MM' with zero-padded fields.

    Zero renders as '+00:00'. Offsets smaller than one hour keep their sign, so -30 gives
    '-00:30'. Raises TypeError / ValueError exactly like to_local for bad offsets.
    """
    _check_offset(offset_minutes)
    sign = "-" if offset_minutes < 0 else "+"
    hours, minutes = divmod(abs(offset_minutes), 60)
    return f"{sign}{hours:02d}:{minutes:02d}"


def parse_offset(text: str) -> int:
    """Parse an offset string into minutes east of UTC.

    Accepted forms: 'Z' or 'z' (zero), '+HH', '+HHMM' and '+HH:MM', each with '+' or '-' and
    exactly two digits per field. '-00:00' parses to 0. Minutes must be below 60 and the result
    must lie in -720..840. Raises ValueError for anything else.
    """
    if text in ("Z", "z"):
        return 0
    match = _OFFSET_RE.match(text)
    if match is None:
        raise ValueError("unrecognised offset: %r" % (text,))
    sign, hours, minutes = match.groups()
    minutes = int(minutes) if minutes is not None else 0
    if minutes >= 60:
        raise ValueError("minutes field must be below 60")
    total = int(hours) * 60 + minutes
    if sign == "-":
        total = -total
    _check_offset(total)
    return total


def day_rollover(utc: datetime, offset_minutes: int) -> int:
    """Return how many calendar days the local date is ahead of the UTC date.

    The result is -1 when local time is still on the previous UTC date, 0 when both dates are
    equal and 1 when local time has moved to the next UTC date. Validation follows to_local.
    """
    local = to_local(utc, offset_minutes)
    return (local.date() - utc.date()).days


def same_local_date(utc: datetime, offset_a: int, offset_b: int) -> bool:
    """Return True if the instant falls on the same calendar date at both offsets.

    Both offsets are in minutes and validated as in to_local.
    """
    return to_local(utc, offset_a).date() == to_local(utc, offset_b).date()


def round_to_half_hour(offset_minutes: int) -> int:
    """Round an offset to the nearest multiple of 30 minutes.

    A value exactly halfway between two multiples (an odd multiple of 15, such as 15 or -45)
    is rounded away from zero: 15 -> 30, -15 -> -30, 45 -> 60. Values already on a multiple
    of 30 are returned unchanged. Validation follows to_local.
    """
    _check_offset(offset_minutes)
    sign = -1 if offset_minutes < 0 else 1
    return sign * ((abs(offset_minutes) + 15) // 30 * 30)


def local_midnight_utc(utc: datetime, offset_minutes: int) -> datetime:
    """Return the UTC instant of the latest local midnight at or before the given instant.

    An instant that is exactly a local midnight returns itself. The result is a naive UTC
    datetime. Validation follows to_local.
    """
    local = to_local(utc, offset_minutes)
    midnight = local.replace(hour=0, minute=0, second=0, microsecond=0)
    return to_utc(midnight, offset_minutes)


def nominal_offset_for_longitude(degrees_east: float) -> int:
    """Return the nominal solar offset in minutes for a longitude.

    Each degree is 4 minutes, so the result is degrees_east * 4 rounded to an integer with
    Python's round(): exact halves go to the even neighbour (0.125 -> 0, 0.375 -> 2). The
    longitude must lie in -180..180 inclusive, otherwise ValueError is raised.
    """
    if degrees_east < -180 or degrees_east > 180:
        raise ValueError("longitude out of range")
    return round(degrees_east * 4)


def wall_clock_shift_minutes(from_offset: int, to_offset: int) -> int:
    """Return the minutes to add to a wall-clock time at from_offset to get the same instant
    at to_offset.

    Both offsets are in minutes and validated as in to_local. Moving from UTC+05:30 (330) to
    UTC-03:30 (-210) gives -540; moving to a larger offset gives a positive result.
    """
    _check_offset(from_offset)
    _check_offset(to_offset)
    return to_offset - from_offset
