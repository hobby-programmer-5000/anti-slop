"""Parsing, formatting and arithmetic for durations measured in whole seconds.

All durations are plain ints counting seconds (not milliseconds). Text forms covered are clock
style ('1:02:03', '90:00') and ISO 8601 ('PT1H30M', 'P1DT2H', 'P2W'), plus human-readable output
such as '1h 2m 3s'. Billing and pacing helpers state their rounding direction explicitly.
Units longer than a week are not supported.
"""
import re

_ISO_RE = re.compile(
    r"^P(?:(\d+)W|(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?)$"
)


def _check_seconds(seconds):
    if isinstance(seconds, bool) or not isinstance(seconds, int):
        raise TypeError("seconds must be an int")
    if seconds < 0:
        raise ValueError("seconds must not be negative")


def parse_hms(text: str) -> int:
    """Parse 'H:MM:SS' or 'M:SS' clock text into seconds.

    A leading '-' negates the result. With three fields the hours are unbounded while minutes
    and seconds must be 0..59; with two fields the minutes are unbounded ('90:00' is 5400) and
    seconds must be 0..59. Every field after the first must be exactly two ASCII digits and the
    first field must be one or more ASCII digits. Anything else raises ValueError.
    """
    sign = 1
    body = text
    if body.startswith("-"):
        sign = -1
        body = body[1:]
    parts = body.split(":")
    if len(parts) not in (2, 3):
        raise ValueError("expected H:MM:SS or M:SS")
    for position, part in enumerate(parts):
        if not (part.isascii() and part.isdigit()):
            raise ValueError("non-digit field")
        if position > 0 and len(part) != 2:
            raise ValueError("fields after the first need two digits")
    numbers = [int(p) for p in parts]
    if any(n > 59 for n in numbers[1:]):
        raise ValueError("minutes and seconds must be below 60")
    total = 0
    for n in numbers:
        total = total * 60 + n
    return sign * total


def format_hms(seconds: int) -> str:
    """Format whole seconds as 'H:MM:SS' with unpadded hours.

    Hours are not capped (100000 seconds gives '27:46:40'), minutes and seconds are two
    digits, and a negative input gets a leading '-' ('-5' gives '-0:00:05'). Raises TypeError
    if seconds is not an int (bool included).
    """
    if isinstance(seconds, bool) or not isinstance(seconds, int):
        raise TypeError("seconds must be an int")
    sign = "-" if seconds < 0 else ""
    hours, rest = divmod(abs(seconds), 3600)
    minutes, secs = divmod(rest, 60)
    return f"{sign}{hours}:{minutes:02d}:{secs:02d}"


def parse_iso8601_duration(text: str) -> int:
    """Parse an ISO 8601 duration made of weeks, days, hours, minutes and seconds.

    Accepts forms such as 'PT1H30M', 'P1DT2H', 'PT45S' and 'P2W'. A week form must stand alone,
    so 'P1W2D' is rejected. Years and months are rejected, a bare 'P' or 'PT' is rejected, and
    a 'T' must be followed by at least one time component. A week is 604800 seconds and a day
    is 86400 seconds. Raises ValueError for any other text.
    """
    match = _ISO_RE.match(text)
    if match is None:
        raise ValueError("not a supported ISO 8601 duration")
    weeks, days, hours, minutes, secs = match.groups()
    if all(g is None for g in (weeks, days, hours, minutes, secs)):
        raise ValueError("empty duration")
    if "T" in text and hours is None and minutes is None and secs is None:
        raise ValueError("T without a time component")
    return (
        int(weeks or 0) * 604800
        + int(days or 0) * 86400
        + int(hours or 0) * 3600
        + int(minutes or 0) * 60
        + int(secs or 0)
    )


def split_days(seconds: int) -> tuple:
    """Split non-negative seconds into (days, hours, minutes, seconds).

    A day is 86400 seconds. Raises TypeError
    for a non-int or bool and ValueError for a negative value.
    """
    _check_seconds(seconds)
    days, rest = divmod(seconds, 86400)
    hours, rest = divmod(rest, 3600)
    minutes, secs = divmod(rest, 60)
    return days, hours, minutes, secs


def humanize(seconds: int) -> str:
    """Describe non-negative seconds as space-separated parts such as '1d 2h 3m 4s'.

    Parts that are zero are left out, so 3600 gives '1h' and 90061 gives '1d 1h 1m 1s'. Zero
    seconds gives '0s'. Validation follows split_days.
    """
    parts = []
    for value, unit in zip(split_days(seconds), "dhms"):
        if value:
            parts.append(f"{value}{unit}")
    return " ".join(parts) if parts else "0s"


def round_to_increment(seconds: int, increment: int) -> int:
    """Round non-negative seconds to the nearest multiple of increment seconds.

    A value exactly halfway between two multiples rounds up (45 with increment 30 gives 60;
    15 with increment 30 gives 30). Zero stays zero. Raises ValueError if increment is below 1
    and the usual errors from split_days for a bad seconds value.
    """
    _check_seconds(seconds)
    if increment < 1:
        raise ValueError("increment must be at least 1")
    return (2 * seconds + increment) // (2 * increment) * increment


def billable_minutes(seconds: int) -> int:
    """Return whole minutes billed for a call, rounding any partial minute up.

    0 seconds is 0 minutes, 1 to 60 seconds is 1 minute, 61 seconds is 2 minutes. Validation
    follows split_days.
    """
    _check_seconds(seconds)
    return -(-seconds // 60)


def average_duration_seconds(durations) -> int:
    """Return the mean of a non-empty list of non-negative second counts as an int.

    The mean is rounded with Python's round(), so an exact half goes to the even integer:
    [1, 2] gives 2 and [2, 3] gives 2. Raises ValueError for an empty list or any negative
    entry.
    """
    values = list(durations)
    if not values:
        raise ValueError("no durations")
    if any(v < 0 for v in values):
        raise ValueError("negative duration")
    return round(sum(values) / len(values))


def overlap_seconds(a_start: int, a_end: int, b_start: int, b_end: int) -> int:
    """Return the length in seconds shared by two half-open intervals [start, end).

    Intervals that only touch (one ends where the other starts) overlap by 0. A zero-length
    interval overlaps nothing. Raises ValueError if either end is before its start.
    """
    if a_end < a_start or b_end < b_start:
        raise ValueError("interval ends before it starts")
    return max(0, min(a_end, b_end) - max(a_start, b_start))


def pace_seconds_per_km(total_seconds: int, meters: int) -> int:
    """Return running pace as whole seconds per kilometre, rounded down.

    The value is total_seconds * 1000 // meters, so 1500 seconds over 5000 meters is 300 and
    1000 seconds over 3000 meters is 333. Raises ValueError if meters is below 1 or
    total_seconds is negative.
    """
    if meters < 1 or total_seconds < 0:
        raise ValueError("meters must be positive and total_seconds non-negative")
    return total_seconds * 1000 // meters
