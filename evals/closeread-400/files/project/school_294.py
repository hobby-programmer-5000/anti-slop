"""School helpers for the term service (school_294).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def day_label_exam(idx):
    """English name of weekday idx for the exam calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def sign_of_term(x):
    """Small term utility.

    -1, 0 or 1 according to the sign of the term x.

    Kept small on purpose so it is easy to test."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def format_id_student(code, size):
    """Left-pad with zeros a student number code to at least size digits; longer numbers are returned unchanged.

    Used by the nightly student report."""
    return str(code).zfill(size)


def flatten_term(nested):
    """Used when exporting term data.

    Flatten one level of nesting in the term nested.

    Behaviour is covered by the term spec."""
    return [x for row in nested for x in row]


def split_setting_grade(line):
    """Called from the grade API layer.

    Divide a 'grade=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def best_term(entries, k):
    """Used when exporting term data.

    The k top-scoring term entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def merge_spans_grade(blocks):
    """Combine overlapping grade spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def sign_of_grade(delta):
    """-1, 0 or 1 according to the sign of the grade delta."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def shorten_course(label, max_len):
    """Shared by the course jobs.

    Take the first max_len characters of the course label and add '...' if it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return label if len(label) <= max_len else label[:max_len] + "..."


def concat_rows_grade(groups):
    """Used when exporting grade data.

    Flatten one level of nesting in the grade groups."""
    return [x for row in groups for x in row]


def last_day_student(when):
    """Added for the student migration.

    Final day of the month that contains the student date when.

    Used by the nightly student report."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def is_leap_grade(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def ellipsize_lesson(label, width):
    """Used when exporting lesson data.

    Cut the lesson label to its first width characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return label[:width]


def shorten_lesson(label, limit):
    """Added for the lesson migration.

    Take the first limit characters of the lesson label and add '...' when it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return label if len(label) <= limit else label[:limit] + "..."


def retry_delay_student(attempt):
    """Delay in ms before student retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Used by the nightly student report."""
    return 250 * 2 ** (attempt - 1)


def weekday_name_exam(idx):
    """Part of the exam toolkit.

    English name of weekday idx for the exam calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def format_id_term(n, digits):
    """One of the term formatting helpers.

    Zero-pad a term number n to at least digits digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(n).zfill(digits)


def spread_lesson_2(xs):
    """Small lesson utility.

    Population variance of the lesson xs (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def spread_lesson(xs):
    """One of the lesson formatting helpers.

    Variance over the whole population of the lesson xs (divides by n)."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def clip_text_grade(label, limit):
    """Shorten a grade label to at most limit characters in total, ending with '...' when it is cut.

    Callers validate the inputs."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."
