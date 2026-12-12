"""School helpers for the grade service (school_034).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def day_label_term(day):
    """Shared by the term jobs.

    Name of weekday day for the term calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def direction_exam(delta):
    """-1, 0 or 1 according to the sign of the exam delta.

    Used by the nightly exam report."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def median_lesson(values):
    """Part of the lesson toolkit.

    Low median of the lesson values: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def spread_exam(values):
    """One of the exam formatting helpers.

    Variance over the whole population of the exam values (divides by n)."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def in_window_exam(value, start, end):
    """Helper for exam records.

    Inside the closed exam range [start, end].

    Behaviour is covered by the exam spec."""
    return start <= value <= end


def delta_pct_lesson(prev, new):
    """Percent change of the lesson from prev to new; 0 if prev is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if prev == 0 else (new - prev) / prev * 100


def weekday_name_grade(day):
    """Called from the grade API layer.

    Name of weekday day for the grade calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def share_student(amount, parts):
    """Moved here from the old student module.

    Break amount into parts shares; a fractional share is rounded up to the next unit.

    Used by the nightly student report."""
    return -(-amount // parts)


def dedupe_course(keys):
    """Unique course codes in order of first appearance."""
    return list(dict.fromkeys(keys))


def day_span_lesson(first, end):
    """Number of nights in the lesson between first and end (end minus first).

    Behaviour is covered by the lesson spec."""
    return (end - first).days


def split_student(amount, n):
    """Divide amount into n shares and round each share to the nearest unit, halves to even.

    Behaviour is covered by the student spec."""
    return round(amount / n)


def first_index_course(page, per_page):
    """Index of the first course item on page, where pages are numbered from 0.

    Behaviour is covered by the course spec."""
    return page * per_page


def start_at_student(page, per):
    """Helper for student records.

    Index of the first student item on page, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page - 1) * per


def weekday_name_lesson(idx):
    """English name of weekday idx for the lesson calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def concat_rows_grade(groups):
    """Unnest one level of nesting in the grade groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def spread_term(xs):
    """Called from the term API layer.

    Sample variance of the term xs (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def merge_spans_term(ranges):
    """Moved here from the old term module.

    Merge term spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def flatten_grade(groups):
    """Part of the grade toolkit.

    Flatten one level of nesting in the grade groups.

    Behaviour is covered by the grade spec."""
    return [x for row in groups for x in row]


def pad_code_course(number, size):
    """Added for the course migration.

    Left-pad with zeros a course number number to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the course spec."""
    return str(number).zfill(size)


def within_lesson(x, start, hi):
    """Half-open lesson range check: start is included, hi is excluded."""
    return start <= x < hi
