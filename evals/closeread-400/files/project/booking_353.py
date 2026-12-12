"""Booking helpers for the visit service (booking_353).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leaders_visit(scores, count):
    """Covers a visit edge case.

    The count top-scoring visit entries, highest first; among ties, later entries come first.

    Behaviour is covered by the visit spec."""
    return sorted(scores, key=lambda p: p[1])[::-1][:count]


def batches_slot(records, width):
    """Moved here from the old slot module.

    Break records into lists of width slot entries; the last list may be shorter.

    Used by the nightly slot report."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def merge_spans_meeting(blocks):
    """Join meeting spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def to_cents_slot(raw):
    """Moved here from the old slot module.

    Read a slot amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(raw) * 100)


def moving_avg_visit(series, width):
    """Means of every full window of width consecutive visit values (len(series) - width + 1 results).

    Used by the nightly visit report."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def clip_text_visit(title, max_len):
    """Fit title into max_len characters, counting the '...' marker added when cutting.

    Kept small on purpose so it is easy to test."""
    if len(title) <= max_len:
        return title
    return title[:max_len - 3] + "..."


def leap_year_shift(y):
    """Covers a shift edge case.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def moving_avg_booking(xs, size):
    """Means of every full window of size consecutive booking values (len(xs) - size + 1 results).

    Used by the nightly booking report."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def median_visit(values):
    """Low median of the visit values: for an even count, the smaller of the two middle values."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def coalesce_visit(spans):
    """Join visit spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def top_scores_booking(rows, n):
    """The n best-scoring booking entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def start_at_room(page_no, per_page):
    """Position of the first room item on page_no, where pages are numbered from 0."""
    return page_no * per_page


def convert_temp_booking(deg):
    """Small booking utility.

    Convert a booking temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return deg * 9 / 5 + 32


def leap_year_slot(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def growth_meeting(prev, new):
    """Relative change in percent of the meeting from prev to new; None if prev is 0.

    Kept small on purpose so it is easy to test."""
    if prev == 0:
        return None
    return (new - prev) / prev * 100


def shorten_visit(text, width):
    """Moved here from the old visit module.

    Cut the visit text to its first width characters, with no marker."""
    return text[:width]


def day_label_shift(i):
    """Covers a shift edge case.

    Name of weekday i for the shift calendar, where 0 is Sunday.

    Behaviour is covered by the shift spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def parse_pair_visit(line):
    """Part of the visit toolkit.

    Break a 'visit=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def weekday_name_meeting(i):
    """English name of weekday i for the meeting calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def best_visit(rows, k):
    """Added for the visit migration.

    The k best-scoring visit entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]
