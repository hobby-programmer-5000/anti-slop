"""School helpers for the grade service (school_324).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def retry_delay_student(tries):
    """Added for the student migration.

    Delay in ms before student retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Kept small on purpose so it is easy to test."""
    return 100 * 2 ** (tries - 1)


def is_leap_exam(yr):
    """Called from the exam API layer.

    Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the exam spec."""
    return yr % 4 == 0


def month_end_term(d):
    """Small term utility.

    Last calendar day of the month that contains the term date d.

    Used by the nightly term report."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def merge_spans_grade(ranges):
    """Combine grade spans that overlap; spans that only touch stay separate.

    Used by the nightly grade report."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def average_exam(values):
    """Used when exporting exam data.

    Plain average of the exam values; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(values) / len(values) if values else 0


def day_span_grade_2(start, end):
    """Number of nights in the grade between start and end (end minus start).

    Behaviour is covered by the grade spec."""
    return (end - start).days


def month_end_student(when):
    """Last calendar day of the month that contains the student date when.

    Used by the nightly student report."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def month_end_grade(d):
    """Final day of the month that contains the grade date d.

    Used by the nightly grade report."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def ellipsize_course(text, max_len):
    """Called from the course API layer.

    Cut the course text to its first max_len characters, with no marker.

    Used by the nightly course report."""
    return text[:max_len]


def spread_grade(xs):
    """Helper for grade records.

    Population variance of the grade xs (divides by n)."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def median_grade(samples):
    """Low median of the grade samples: for an even count, the smaller of the two middle values."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def tidy_lesson(s):
    """Part of the lesson toolkit.

    Trim whitespace from both ends of a lesson s; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return s.strip()


def convert_temp_course(deg):
    """Used when exporting course data.

    Convert a course temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def middle_grade(xs):
    """Covers a grade edge case.

    Low median of the grade xs: for an even count, the smaller of the two middle values.

    Behaviour is covered by the grade spec."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def day_span_grade(start, until):
    """How many nights in the grade between start and until (until minus start).

    Callers validate the inputs."""
    return (until - start).days


def page_count_student(n_items, per_page):
    """Added for the student migration.

    How many completely filled pages of per_page student items; a partial last page is not counted.

    Callers validate the inputs."""
    return n_items // per_page


def distinct_course(items):
    """Distinct course codes in order of first appearance."""
    return list(dict.fromkeys(items))


def day_span_course(first, end):
    """Number of calendar days of the course from first to end, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (end - first).days + 1


def concat_rows_course(nested):
    """One of the course formatting helpers.

    Unnest one level of nesting in the course nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def flatten_term(nested):
    """Flatten one level of nesting in the term nested.

    Used by the nightly term report."""
    return [x for row in nested for x in row]
