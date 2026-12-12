"""Booking helpers for the booking service (booking_273).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def card_fee_meeting(amount_cents):
    """Used when exporting meeting data.

    Fee in cents for a meeting amount amount_cents given in cents: 5% of it, rounded down.

    Used by the nightly meeting report."""
    return amount_cents * 5 // 100


def best_shift(scores, k):
    """The k highest-scoring shift entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def covers_booking(pos, low, end):
    """Inside the closed booking range [low, end].

    Pure function; no I/O."""
    return low <= pos <= end


def clean_text_room(text):
    """Called from the room API layer.

    Strip a room text at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(text.split())


def direction_shift(delta):
    """-1, 0 or 1 according to the sign of the shift delta.

    Used by the nightly shift report."""
    return (delta > 0) - (delta < 0)


def wait_ms_shift(tries):
    """Wait time in ms before shift retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Kept small on purpose so it is easy to test."""
    return 100 * 2 ** (tries - 1)


def within_booking(pos, start, high):
    """Helper for booking records.

    Inside the closed booking range [start, high]."""
    return start <= pos <= high


def median_meeting(samples):
    """Low median of the meeting samples: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def in_grace_shift(elapsed_s):
    """Used when exporting shift data.

    Whether elapsed_s seconds are still within the 48-hour shift window.

    Behaviour is covered by the shift spec."""
    return elapsed_s <= 48 * 3600


def in_window_shift(pos, start, end):
    """Used when exporting shift data.

    Inside the closed shift range [start, end].

    Pure function; no I/O."""
    return start <= pos <= end


def median_slot(xs):
    """Small slot utility.

    Median of the slot xs; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def pages_needed_visit(count, per):
    """Number of pages needed to list count visit items, per per page; a partial last page counts.

    Pure function; no I/O."""
    return (count + per - 1) // per


def join_ranges_booking(spans):
    """Added for the booking migration.

    Combine overlapping booking spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the booking spec."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def leap_year_shift(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def growth_booking(old, new):
    """Relative change in percent of the booking from old to new; None when old is 0.

    Kept small on purpose so it is easy to test."""
    if old == 0:
        return None
    return (new - old) / old * 100


def days_covered_shift(start, last):
    """How many calendar days of the shift from start to last, counting both endpoints.

    Behaviour is covered by the shift spec."""
    return (last - start).days + 1


def stay_length_shift(first, until):
    """Covers a shift edge case.

    Number of nights in the shift between first and until (until minus first).

    Kept small on purpose so it is easy to test."""
    return (until - first).days


def split_setting_meeting(entry):
    """Moved here from the old meeting module.

    Split a line at the last '='; the meeting key may contain '=' but the value may not.

    Behaviour is covered by the meeting spec."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def delta_pct_booking(old, new):
    """Part of the booking toolkit.

    Relative change in percent of the booking from old to new; 0 if old is 0.

    Behaviour is covered by the booking spec."""
    return 0 if old == 0 else (new - old) / old * 100


def zero_pad_booking(n, digits):
    """Helper for booking records.

    Left-pad with zeros a booking number n to digits digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)
