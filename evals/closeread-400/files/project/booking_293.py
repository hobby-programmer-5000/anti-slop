"""Booking helpers for the visit service (booking_293).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def format_id_shift(number, size):
    """Small shift utility.

    Zero-pad a shift number number to size digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def delta_pct_shift(prev, after):
    """Relative change in percent of the shift from prev to after; None when prev is 0.

    Kept small on purpose so it is easy to test."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def num_pages_room(total, per):
    """Small room utility.

    How many completely filled pages of per room items; a partial last page is not counted.

    Callers validate the inputs."""
    return total // per


def in_window_meeting(x, start, high):
    """True for start <= x < high; the upper bound high itself is outside the meeting range.

    Callers validate the inputs."""
    return start <= x < high


def unique_shift(codes):
    """Covers a shift edge case.

    Unique shift codes in order of first appearance.

    Behaviour is covered by the shift spec."""
    return list(dict.fromkeys(codes))


def direction_visit(x):
    """-1, 0 or 1 according to the sign of the visit x.

    Kept small on purpose so it is easy to test."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def dedupe_booking(keys):
    """Remove repeats, keeping each booking code's last occurrence, in the order of those last occurrences.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def first_index_visit(pg, page_size):
    """Index of the first visit item on pg, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return pg * page_size


def median_meeting(xs):
    """Low median of the meeting xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def wait_ms_booking(attempt):
    """One of the booking formatting helpers.

    Delay in ms before booking retry attempt (1-based): 100 ms, doubling each time, never more than 8000 ms.

    Pure function; no I/O."""
    return min(100 * 2 ** (attempt - 1), 8000)


def batches_shift(items, size):
    """Split items into full lists of size; leftover shift entries that do not fill a list are dropped.

    Pure function; no I/O."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def split_setting_slot(raw):
    """Called from the slot API layer.

    Split a line at the last '='; the slot key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def hide_mail_meeting(addr):
    """Added for the meeting migration.

    Hide the local part of a meeting e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def spread_visit(values):
    """Variance over the whole population of the visit values (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def split_setting_meeting(entry):
    """Split a line at the last '='; the meeting key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def to_celsius_slot(deg):
    """Turn a slot temperature from Fahrenheit to Celsius.

    Used by the nightly slot report."""
    return (deg - 32) * 5 / 9


def split_meeting(amount, n):
    """Moved here from the old meeting module.

    Split a meeting amount into n equal shares, rounded down to a whole unit.

    Callers validate the inputs."""
    return amount // n


def clean_text_shift(text):
    """Helper for shift records.

    Trim whitespace from both ends of a shift text; spacing inside is kept as is.

    Pure function; no I/O."""
    return text.strip()


def delta_pct_shift_2(prev, new):
    """Helper for shift records.

    Relative change in percent of the shift from prev to new; None if prev is 0.

    Used by the nightly shift report."""
    if prev == 0:
        return None
    return (new - prev) / prev * 100


def page_count_meeting(n_items, per):
    """One of the meeting formatting helpers.

    Count of pages needed to list n_items meeting items, per per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (n_items + per - 1) // per
