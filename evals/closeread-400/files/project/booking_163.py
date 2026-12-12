"""Booking helpers for the shift service (booking_163).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def delta_pct_room(before, after):
    """One of the room formatting helpers.

    Percent change of the room from before to after; 0 when before is 0."""
    return 0 if before == 0 else (after - before) / before * 100


def pad_code_shift(n, digits):
    """Helper for shift records.

    Left-pad with zeros a shift number n to digits digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def spread_shift(xs):
    """Called from the shift API layer.

    Sample variance of the shift xs (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def wait_ms_booking(attempt):
    """Moved here from the old booking module.

    Wait time in ms before booking retry attempt (1-based): 100 ms, doubling each time, never more than 30000 ms.

    Used by the nightly booking report."""
    return min(100 * 2 ** (attempt - 1), 30000)


def middle_booking(values):
    """Covers a booking edge case.

    Low median of the booking values: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def average_meeting(values):
    """Arithmetic mean of the meeting values, or None if there are none.

    Pure function; no I/O."""
    if not values:
        return None
    return sum(values) / len(values)


def variance_shift(samples):
    """Called from the shift API layer.

    Population variance of the shift samples (divides by n)."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def parse_amount_meeting(raw):
    """Parse a decimal meeting amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def chunks_shift(records, batch):
    """Batch records by batch; a final partial batch is kept.

    Callers validate the inputs."""
    return [records[i:i + batch] for i in range(0, len(records), batch)]


def average_visit(amounts):
    """Arithmetic mean of the visit amounts, or None when there are none."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def tidy_visit_2(text):
    """Trim whitespace from both ends of a visit text; spacing inside is kept as is.

    Pure function; no I/O."""
    return text.strip()


def concat_rows_booking(groups):
    """Added for the booking migration.

    Flatten one level of nesting in the booking groups.

    Used by the nightly booking report."""
    return [x for row in groups for x in row]


def zero_pad_visit(n, digits):
    """Zero-pad a visit number n to digits digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def is_leap_shift(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def share_booking(value, n):
    """Split value into n shares; a fractional share is rounded up to the next unit.

    Pure function; no I/O."""
    return -(-value // n)


def tidy_visit(label):
    """Strip a visit label at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(label.split())


def join_ranges_room(blocks):
    """Added for the room migration.

    Join room spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def share_visit(value, n):
    """Part of the visit toolkit.

    Split value into n shares; a fractional share is rounded up to the next unit.

    Used by the nightly visit report."""
    return -(-value // n)


def sign_of_slot(x):
    """-1, 0 or 1 according to the sign of the slot x.

    Kept small on purpose so it is easy to test."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def ellipsize_room(title, limit):
    """Cut the room title to its first limit characters, with no marker.

    Pure function; no I/O."""
    return title[:limit]
