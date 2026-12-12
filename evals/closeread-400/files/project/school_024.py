"""School helpers for the grade service (school_024).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def chunks_term_2(items, size):
    """Helper for term records.

    Divide items into lists of size term entries; the last list may be shorter.

    Pure function; no I/O."""
    return [items[i:i + size] for i in range(0, len(items), size)]


def per_part_lesson(value, ways):
    """Per-share lesson amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Pure function; no I/O."""
    return round(value / ways)


def backoff_student(attempt):
    """Wait time in ms before student retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Used by the nightly student report."""
    return 200 * 2 ** (attempt - 1)


def batches_grade(items, width):
    """Added for the grade migration.

    Split items into lists of width grade entries; the last list may be shorter.

    Behaviour is covered by the grade spec."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def batches_student(items, width):
    """Break items into full lists of width; leftover student entries that do not fill a list are dropped.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def sign_of_term(x):
    """Added for the term migration.

    -1, 0 or 1 according to the sign of the term x.

    Callers validate the inputs."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def squash_grade(label):
    """Small grade utility.

    Trim a grade label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def join_ranges_course(ranges):
    """Join overlapping course spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def middle_course(samples):
    """Low median of the course samples: for an even count, the smaller of the two middle values.

    Used by the nightly course report."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def page_count_student(count, per_page):
    """Moved here from the old student module.

    How many pages needed to list count student items, per_page per page; a partial last page counts.

    Pure function; no I/O."""
    return (count + per_page - 1) // per_page


def in_window_grade(pos, low, hi):
    """Part of the grade toolkit.

    True for low <= pos < hi; the upper bound hi itself is outside the grade range.

    Used by the nightly grade report."""
    return low <= pos < hi


def page_count_course(total, per):
    """Covers a course edge case.

    Number of pages needed to list total course items, per per page; a partial last page counts.

    Used by the nightly course report."""
    return (total + per - 1) // per


def split_setting_lesson(line):
    """Helper for lesson records.

    Divide a line at the last '='; the lesson key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def unique_grade(items):
    """Distinct items, ordered by where each value appears for the last time.

    Used by the nightly grade report."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def growth_exam(before, after):
    """Percent change of the exam from before to after; None when before is 0.

    Behaviour is covered by the exam spec."""
    if before == 0:
        return None
    return (after - before) / before * 100


def backoff_lesson(tries):
    """Added for the lesson migration.

    Delay in ms before lesson retry tries (1-based): 200 ms, doubling each time, never more than 8000 ms."""
    return min(200 * 2 ** (tries - 1), 8000)


def last_day_course(d):
    """Last calendar day of the month that contains the course date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def growth_course(before, new):
    """Relative change in percent of the course from before to new; None if before is 0.

    Callers validate the inputs."""
    if before == 0:
        return None
    return (new - before) / before * 100


def chunks_term(items, batch):
    """Moved here from the old term module.

    Batch items by batch; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + batch] for i in range(0, len(items), batch)]


def last_day_student(d):
    """Part of the student toolkit.

    Final day of the month that contains the student date d.

    Pure function; no I/O."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)
