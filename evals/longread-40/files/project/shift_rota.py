"""Arithmetic for rotating shift rotas.

A rota is a repeating pattern of shift labels (for example ["D", "D", "N", "N", "-", "-", "-"],
where "-" means a day off). The pattern is pinned to the calendar by an anchor date that gets
pattern[0]. Helpers cover looking up shifts, counting them, rest gaps, night-band minutes,
overtime in quarter-hours and conversion of shift windows to local clock time. Datetimes are
naive; offsets passed to to_local are in minutes.
"""
from datetime import date, datetime, time, timedelta

from tz_offsets import to_local

NIGHT_START_HOUR = 22
NIGHT_END_HOUR = 6


def shift_for_day(pattern, anchor: date, day: date) -> str:
    """Return the label scheduled on day.

    The anchor date gets pattern[0], the next day pattern[1], and so on, wrapping around. Days
    before the anchor wrap backwards, so anchor - 1 day gets the last label. Raises ValueError
    if pattern is empty.
    """
    if not pattern:
        raise ValueError("pattern must not be empty")
    return pattern[(day - anchor).days % len(pattern)]


def count_shift_days(pattern, anchor: date, start: date, end: date, label: str) -> int:
    """Count days from start to end, both inclusive, whose label equals label.

    Returns 0 when end is before start or when label never occurs in pattern. Raises ValueError
    if pattern is empty.
    """
    if not pattern:
        raise ValueError("pattern must not be empty")
    total = (end - start).days + 1
    if total <= 0:
        return 0
    cycles, rest = divmod(total, len(pattern))
    count = cycles * list(pattern).count(label)
    for k in range(rest):
        if shift_for_day(pattern, anchor, start + timedelta(days=k)) == label:
            count += 1
    return count


def next_off_day(pattern, anchor: date, day: date, off_label: str = "-"):
    """Return the first date strictly after day whose label equals off_label.

    The given day itself is never returned, even if it is an off day. Returns None when
    off_label does not occur in pattern, including when pattern is empty.
    """
    if off_label not in pattern:
        return None
    for k in range(1, len(pattern) + 1):
        candidate = day + timedelta(days=k)
        if shift_for_day(pattern, anchor, candidate) == off_label:
            return candidate


def week_index(day: date, anchor: date) -> int:
    """Return the 1-based rota week number of day.

    Weeks are seven-day blocks that start on the anchor date, so the anchor through anchor + 6
    days is week 1 and anchor + 7 days starts week 2. Days before the anchor give 0 for the
    seven days immediately preceding it, -1 for the seven before that, and so on.
    """
    return (day - anchor).days // 7 + 1


def rest_gap_minutes(prev_end: datetime, next_start: datetime) -> int:
    """Return the whole minutes of rest between the end of one shift and the start of the next.

    A partial minute is dropped (rounded down). Equal times give 0. Raises ValueError if
    next_start is earlier than prev_end.
    """
    if next_start < prev_end:
        raise ValueError("next shift starts before the previous one ends")
    return int((next_start - prev_end).total_seconds() // 60)


def overtime_quarter_hours(worked_minutes_by_day, limit_minutes: int) -> int:
    """Return total overtime in quarter-hours across a list of daily worked minutes.

    For each day the excess over limit_minutes is rounded up to a whole number of 15-minute
    blocks; days at or under the limit add nothing. The per-day block counts are summed.
    Raises ValueError if limit_minutes or any worked value is negative. An empty list gives 0.
    """
    if limit_minutes < 0:
        raise ValueError("limit must not be negative")
    blocks = 0
    for worked in worked_minutes_by_day:
        if worked < 0:
            raise ValueError("worked minutes must not be negative")
        excess = worked - limit_minutes
        if excess > 0:
            blocks += -(-excess // 15)
    return blocks


def night_minutes(start: datetime, end: datetime) -> int:
    """Return the whole minutes of [start, end) that fall in the night band 22:00 to 06:00.

    The band runs from 22:00 on one date to 06:00 on the next. The interval is half-open, so
    a shift ending exactly at 22:00 has no night time. Seconds are accumulated first and the
    total is rounded down to whole minutes. Raises ValueError if end is before start.
    """
    if end < start:
        raise ValueError("end before start")
    night = timedelta()
    day = start.date() - timedelta(days=1)
    last = end.date()
    while day <= last:
        band_start = datetime.combine(day, time(NIGHT_START_HOUR))
        band_end = datetime.combine(day + timedelta(days=1), time(NIGHT_END_HOUR))
        low = max(start, band_start)
        high = min(end, band_end)
        if high > low:
            night += high - low
        day += timedelta(days=1)
    return int(night.total_seconds() // 60)


def shift_local_window(utc_start: datetime, length_hours: int, offset_hours: int):
    """Return (local_start, local_end) for a shift starting at a naive UTC datetime.

    length_hours is the shift length in hours and must be a positive int, otherwise ValueError
    is raised. offset_hours is the constant UTC offset in whole hours (5 means UTC+05:00).
    local_end is the exclusive end
    (start plus length), expressed in the same local time.
    """
    if isinstance(length_hours, bool) or not isinstance(length_hours, int) or length_hours < 1:
        raise ValueError("length_hours must be a positive int")
    local_start = to_local(utc_start, offset_hours)
    local_end = to_local(utc_start + timedelta(hours=length_hours), offset_hours)
    return local_start, local_end


def crosses_local_midnight(utc_start: datetime, length_minutes: int, offset_minutes: int) -> bool:
    """Return True if a shift touches two local calendar dates.

    The shift occupies [start, start + length) in whole minutes, so its last minute is
    start + length - 1 minute. A shift that ends exactly at local midnight does not cross it.
    offset_minutes is in minutes. Raises ValueError if length_minutes is below 1.
    """
    if length_minutes < 1:
        raise ValueError("length_minutes must be at least 1")
    first = to_local(utc_start, offset_minutes)
    last = to_local(utc_start + timedelta(minutes=length_minutes - 1), offset_minutes)
    return first.date() != last.date()
