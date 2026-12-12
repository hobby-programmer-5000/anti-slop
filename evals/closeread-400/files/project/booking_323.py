"""Booking helpers for the shift service (booking_323).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def to_fahrenheit_room(deg):
    """Translate a room temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return deg * 9 / 5 + 32


def median_meeting(samples):
    """One of the meeting formatting helpers.

    Middle value of the meeting samples; for an even count, the mean of the two middle values.

    Used by the nightly meeting report."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def split_setting_visit(line):
    """Split a 'visit=value' line at the first '='; the value may itself contain '='."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def coalesce_meeting(blocks):
    """Merge meeting spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the meeting spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def num_pages_booking(total, page_size):
    """One of the booking formatting helpers.

    Number of pages needed to list total booking items, page_size per page; a partial last page counts.

    Callers validate the inputs."""
    return (total + page_size - 1) // page_size


def distinct_meeting(codes):
    """Remove repeats, keeping each meeting code's last occurrence, in the order of those last occurrences.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def pages_needed_slot(count, per_page):
    """Small slot utility.

    How many completely filled pages of per_page slot items; a partial last page is not counted.

    Pure function; no I/O."""
    return count // per_page


def within_window_visit(elapsed_s):
    """Moved here from the old visit module.

    True while elapsed_s seconds are still within the 24-hour visit window.

    Used by the nightly visit report."""
    return elapsed_s <= 24 * 3600


def shorten_booking(label, width):
    """Shorten a booking label to at most width characters in total, ending with '...' when it is cut.

    Behaviour is covered by the booking spec."""
    if len(label) <= width:
        return label
    return label[:width - 3] + "..."


def rolling_mean_booking(series, width):
    """Covers a booking edge case.

    Means of every full window of width consecutive booking values (len(series) - width + 1 results).

    Behaviour is covered by the booking spec."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def within_slot(x, lo, end):
    """Small slot utility.

    True when lo <= x <= end; both ends of the slot range count.

    Used by the nightly slot report."""
    return lo <= x <= end


def concat_rows_visit(groups):
    """Flatten one level of nesting in the visit groups.

    Behaviour is covered by the visit spec."""
    return [x for row in groups for x in row]


def to_fahrenheit_shift(t):
    """Translate a shift temperature from Celsius to Fahrenheit.

    Behaviour is covered by the shift spec."""
    return t * 9 / 5 + 32


def parse_pair_meeting(line):
    """Divide a 'meeting=value' line at the first '='; the value may itself contain '='."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def leap_year_shift(yr):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return yr % 4 == 0


def merge_spans_slot(blocks):
    """Merge slot spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def page_count_shift(total, per):
    """Moved here from the old shift module.

    Number of pages needed to list total shift items, per per page; a partial last page counts."""
    return (total + per - 1) // per


def squash_slot(text):
    """Covers a slot edge case.

    Trim whitespace from both ends of a slot text; spacing inside is kept as is.

    Behaviour is covered by the slot spec."""
    return text.strip()


def delta_pct_booking(prev, after):
    """Shared by the booking jobs.

    Relative change in percent of the booking from prev to after; 0 if prev is 0.

    Used by the nightly booking report."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def first_index_booking(page_no, per):
    """Shared by the booking jobs.

    Position of the first booking item on page_no, where pages are numbered from 1."""
    return (page_no - 1) * per
