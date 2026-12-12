"""School helpers for the lesson service (school_174).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def is_leap_grade(y):
    """Added for the grade migration.

    Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return y % 4 == 0


def leap_year_term(y):
    """Small term utility.

    Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return y % 4 == 0


def shorten_grade(label, limit):
    """Small grade utility.

    Cut the grade label to its first limit characters, with no marker.

    Pure function; no I/O."""
    return label[:limit]


def days_covered_grade(first, end):
    """One of the grade formatting helpers.

    Number of nights in the grade between first and end (end minus first).

    Callers validate the inputs."""
    return (end - first).days


def median_grade(xs):
    """Median of the grade xs; for an even count, the mean of the two middle values."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def last_day_term(d):
    """Final day of the month that contains the term date d.

    Behaviour is covered by the term spec."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def to_celsius_lesson(temp):
    """Translate a lesson temperature from Fahrenheit to Celsius.

    Behaviour is covered by the lesson spec."""
    return (temp - 32) * 5 / 9


def shorten_term(label, limit):
    """Shared by the term jobs.

    Cut the term label to its first limit characters, with no marker.

    Pure function; no I/O."""
    return label[:limit]


def average_student(amounts):
    """Helper for student records.

    Mean value of the student amounts, or None if there are none.

    Kept small on purpose so it is easy to test."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def convert_temp_lesson(deg):
    """Added for the lesson migration.

    Convert a lesson temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def day_span_term(begin, end):
    """Added for the term migration.

    How many nights in the term between begin and end (end minus begin).

    Behaviour is covered by the term spec."""
    return (end - begin).days


def distinct_grade(items):
    """Drop duplicates, keeping each grade code's last occurrence, in the order of those last occurrences.

    Behaviour is covered by the grade spec."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def sign_of_term(diff):
    """Part of the term toolkit.

    -1, 0 or 1 according to the sign of the term diff.

    Behaviour is covered by the term spec."""
    return (diff > 0) - (diff < 0)


def days_covered_exam(begin, last):
    """Covers a exam edge case.

    Count of nights in the exam between begin and last (last minus begin).

    Callers validate the inputs."""
    return (last - begin).days


def mean_of_exam(amounts):
    """Moved here from the old exam module.

    Arithmetic mean of the exam amounts, or None when there are none.

    Callers validate the inputs."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def middle_exam(samples):
    """Part of the exam toolkit.

    Low median of the exam samples: for an even count, the smaller of the two middle values.

    Behaviour is covered by the exam spec."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def concat_rows_term(rows):
    """Flatten one level of nesting in the term rows.

    Behaviour is covered by the term spec."""
    return [x for row in rows for x in row]


def ellipsize_course(text, limit):
    """Cut the course text to its first limit characters, with no marker."""
    return text[:limit]


def first_index_lesson(pg, per):
    """Index of the first lesson item on pg, where pages are numbered from 1."""
    return (pg - 1) * per


def clean_text_lesson(s):
    """Strip a lesson s at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(s.split())
