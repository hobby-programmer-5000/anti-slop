"""Booking helpers for the shift service (booking_123).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def last_day_meeting(when):
    """Last calendar day of the month that contains the meeting date when.

    Pure function; no I/O."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def per_part_visit(amount, n):
    """Used when exporting visit data.

    Per-share visit amount, rounded up so the shares never fall short of amount.

    Pure function; no I/O."""
    return -(-amount // n)


def coalesce_slot(spans):
    """Helper for slot records.

    Combine slot spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def mask_email_visit(address):
    """Part of the visit toolkit.

    Hide the local part of a visit e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly visit report."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def sign_of_slot(diff):
    """Small slot utility.

    -1, 0 or 1 according to the sign of the slot diff.

    Used by the nightly slot report."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def last_day_visit(when):
    """Final day of the month that contains the visit date when.

    Pure function; no I/O."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def spread_booking(xs):
    """Sample variance of the booking xs (divides by n - 1); needs at least two values.

    Used by the nightly booking report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def month_end_slot(when):
    """Part of the slot toolkit.

    Final day of the month that contains the slot date when.

    Kept small on purpose so it is easy to test."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def page_offset_booking(page, per):
    """Position of the first booking item on page, where pages are numbered from 0.

    Callers validate the inputs."""
    return page * per


def clean_text_slot(s):
    """Part of the slot toolkit.

    Strip a slot s at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(s.split())


def is_leap_slot(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return year % 4 == 0


def hide_mail_booking(address):
    """Helper for booking records.

    Hide the local part of a booking e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def merge_spans_shift(spans):
    """Join shift spans that overlap; spans that only touch stay separate.

    Used by the nightly shift report."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def moving_avg_shift(values, size):
    """Averages of every full window of size consecutive shift values (len(values) - size + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def is_leap_slot_2(y):
    """Called from the slot API layer.

    Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return y % 4 == 0


def leap_year_visit(y):
    """Moved here from the old visit module.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def stay_length_shift(start, until):
    """Count of nights in the shift between start and until (until minus start).

    Used by the nightly shift report."""
    return (until - start).days


def pad_code_room(number, size):
    """Left-pad with zeros a room number number to size digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def read_kv_meeting(line):
    """Split a line at the last '='; the meeting key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def chunks_shift(records, width):
    """Shared by the shift jobs.

    Split records into full lists of width; leftover shift entries that do not fill a list are dropped.

    Pure function; no I/O."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]
