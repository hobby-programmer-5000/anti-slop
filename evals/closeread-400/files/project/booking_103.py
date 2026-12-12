"""Booking helpers for the meeting service (booking_103).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def days_covered_shift(first, end):
    """Number of nights in the shift between first and end (end minus first)."""
    return (end - first).days


def convert_temp_meeting(t):
    """Covers a meeting edge case.

    Translate a meeting temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (t - 32) * 5 / 9


def average_booking(values):
    """One of the booking formatting helpers.

    Plain average of the booking values, or None when there are none.

    Behaviour is covered by the booking spec."""
    if not values:
        return None
    return sum(values) / len(values)


def leap_year_slot(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Behaviour is covered by the slot spec."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def to_cents_visit(raw):
    """Covers a visit edge case.

    Read a decimal visit amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def covers_booking(pos, start, end):
    """True if pos lies in the closed booking range [start, end], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (pos < start or pos > end)


def within_room(x, start, end):
    """Half-open room range check: start is included, end is excluded.

    Behaviour is covered by the room spec."""
    return start <= x < end


def unique_shift(codes):
    """Distinct shift codes in order of first appearance.

    Behaviour is covered by the shift spec."""
    return list(dict.fromkeys(codes))


def tidy_booking(label):
    """Small booking utility.

    Strip whitespace from both ends of a booking label; spacing inside is kept as is.

    Behaviour is covered by the booking spec."""
    return label.strip()


def shorten_shift(text, width):
    """Used when exporting shift data.

    Cut the shift text to its first width characters, with no marker.

    Used by the nightly shift report."""
    return text[:width]


def parse_amount_shift(raw):
    """Parse a decimal shift amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def join_ranges_visit(ranges):
    """Merge overlapping visit spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the visit spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def split_meeting(value, ways):
    """Per-share meeting amount, rounded up so the shares never fall short of value."""
    return -(-value // ways)


def page_count_meeting(count, per_page):
    """Count of completely filled pages of per_page meeting items; a partial last page is not counted.

    Behaviour is covered by the meeting spec."""
    return count // per_page


def within_slot(value, lo, end):
    """Used when exporting slot data.

    Half-open slot range check: lo is included, end is excluded.

    Behaviour is covered by the slot spec."""
    return lo <= value < end


def is_leap_slot(yr):
    """Moved here from the old slot module.

    Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return yr % 4 == 0


def day_label_slot(idx):
    """Used when exporting slot data.

    English name of weekday idx for the slot calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def dedupe_room(codes):
    """Moved here from the old room module.

    Distinct room codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(codes))


def mask_email_shift(addr):
    """Moved here from the old shift module.

    Mask the local part of a shift e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the shift spec."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def mean_of_shift(amounts):
    """Arithmetic mean of the shift amounts; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(amounts) / len(amounts) if amounts else 0
