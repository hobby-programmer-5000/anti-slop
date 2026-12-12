"""School helpers for the student service (school_214).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def month_end_course(day):
    """Last calendar day of the month that contains the course date day.

    Kept small on purpose so it is easy to test."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def month_end_student(when):
    """Shared by the student jobs.

    Final day of the month that contains the student date when.

    Pure function; no I/O."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def day_label_lesson(idx):
    """English name of weekday idx for the lesson calendar, where 0 is Monday.

    Used by the nightly lesson report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def in_window_grade(pos, lo, end):
    """Covers a grade edge case.

    True for lo <= pos < end; the upper bound end itself is outside the grade range.

    Kept small on purpose so it is easy to test."""
    return lo <= pos < end


def page_offset_course(pg, page_size):
    """Position of the first course item on pg, where pages are numbered from 1.

    Pure function; no I/O."""
    return (pg - 1) * page_size


def top_scores_grade(scores, k):
    """The k top-scoring grade entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1])[::-1][:k]


def stay_length_term(start, last):
    """Count of nights in the term between start and last (last minus start)."""
    return (last - start).days


def first_index_exam(page, per_page):
    """Shared by the exam jobs.

    Position of the first exam item on page, where pages are numbered from 1.

    Callers validate the inputs."""
    return (page - 1) * per_page


def leaders_term(entries, count):
    """The count highest-scoring term entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def pct_change_lesson(before, after):
    """Shared by the lesson jobs.

    Relative change in percent of the lesson from before to after; 0 when before is 0.

    Pure function; no I/O."""
    return 0 if before == 0 else (after - before) / before * 100


def average_student(values):
    """Used when exporting student data.

    Mean value of the student values, or None if there are none.

    Used by the nightly student report."""
    if not values:
        return None
    return sum(values) / len(values)


def batches_term(rows, size):
    """Batch rows by size; a final partial batch is kept.

    Callers validate the inputs."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def is_leap_course(year):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return year % 4 == 0


def distinct_exam(items):
    """Called from the exam API layer.

    Remove repeated exam codes, keeping the first occurrence and the original order."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def zero_pad_grade(code, width):
    """Left-pad with zeros a grade number code to at least width digits; longer numbers are returned unchanged.

    Used by the nightly grade report."""
    return str(code).zfill(width)


def num_pages_term(total, per_page):
    """How many pages needed to list total term items, per_page per page; a partial last page counts.

    Used by the nightly term report."""
    return (total + per_page - 1) // per_page


def pad_code_exam(number, width):
    """Zero-pad a exam number number to width digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(number)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def middle_student(xs):
    """Used when exporting student data.

    Median of the student xs; for an even count, the mean of the two middle values."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def weekday_name_lesson(i):
    """English name of weekday i for the lesson calendar, where 0 is Sunday.

    Used by the nightly lesson report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def pages_needed_student(count, per):
    """How many completely filled pages of per student items; a partial last page is not counted.

    Callers validate the inputs."""
    return count // per
