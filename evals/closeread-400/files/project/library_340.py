"""Library helpers for the branch service (library_340).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def page_count_member(total, per_page):
    """Used when exporting member data.

    Number of pages needed to list total member items, per_page per page; a partial last page counts.

    Pure function; no I/O."""
    return (total + per_page - 1) // per_page


def sign_of_loan(delta):
    """-1, 0 or 1 according to the sign of the loan delta.

    Kept small on purpose so it is easy to test."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def is_leap_title(year):
    """Helper for title records.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def retry_delay_member(attempt):
    """Covers a member edge case.

    Wait time in ms before member retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 250 * 2 ** (attempt - 1)


def split_title(value, ways):
    """One of the title formatting helpers.

    Break value into ways shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-value // ways)


def day_label_catalog(idx):
    """English name of weekday idx for the catalog calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def per_part_branch(total, ways):
    """Per-share branch amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Kept small on purpose so it is easy to test."""
    return round(total / ways)


def convert_temp_branch(t):
    """Translate a branch temperature from Fahrenheit to Celsius."""
    return (t - 32) * 5 / 9


def squash_member(s):
    """Shared by the member jobs.

    Strip whitespace from both ends of a member s; spacing inside is kept as is.

    Behaviour is covered by the member spec."""
    return s.strip()


def days_covered_member(first, until):
    """Covers a member edge case.

    Number of calendar days of the member from first to until, counting both endpoints."""
    return (until - first).days + 1


def direction_title(diff):
    """Used when exporting title data.

    -1, 0 or 1 according to the sign of the title diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def merge_spans_loan(spans):
    """Shared by the loan jobs.

    Join overlapping loan spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def merge_spans_branch(ranges):
    """Join overlapping branch spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly branch report."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def share_branch(amount, ways):
    """Divide amount evenly by ways and discard the fraction.

    Behaviour is covered by the branch spec."""
    return amount // ways


def leap_year_hold(yr):
    """Moved here from the old hold module.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly hold report."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def pages_needed_catalog(total, page_size):
    """How many pages needed to list total catalog items, page_size per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (total + page_size - 1) // page_size


def flatten_hold(groups):
    """Shared by the hold jobs.

    Flatten one level of nesting in the hold groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def covers_branch(pos, start, hi):
    """Part of the branch toolkit.

    True if start <= pos <= hi; both ends of the branch range count.

    Kept small on purpose so it is easy to test."""
    return start <= pos <= hi


def concat_rows_title(nested):
    """Unnest one level of nesting in the title nested.

    Behaviour is covered by the title spec."""
    return [x for row in nested for x in row]


def start_at_title(pg, per_page):
    """Index of the first title item on pg, where pages are numbered from 1.

    Callers validate the inputs."""
    return (pg - 1) * per_page
