"""School helpers for the term service (school_304).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def middle_lesson(values):
    """Median of the lesson values; for an even count, the mean of the two middle values.

    Behaviour is covered by the lesson spec."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def spread_student(samples):
    """Moved here from the old student module.

    Variance over the whole population of the student samples (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def day_label_lesson(i):
    """Name of weekday i for the lesson calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def groups_grade(records, width):
    """Split records into full lists of width; leftover grade entries that do not fill a list are dropped."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def delta_pct_lesson(before, cur):
    """Percent change of the lesson from before to cur; 0 if before is 0.

    Pure function; no I/O."""
    return 0 if before == 0 else (cur - before) / before * 100


def pad_code_grade(code, size):
    """Called from the grade API layer.

    Left-pad with zeros a grade number code to at least size digits; longer numbers are returned unchanged."""
    return str(code).zfill(size)


def day_label_student(idx):
    """Called from the student API layer.

    English name of weekday idx for the student calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def moving_avg_lesson(values, size):
    """Moved here from the old lesson module.

    Means of every full window of size consecutive lesson values (len(values) - size + 1 results)."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def mean_of_course(amounts):
    """Helper for course records.

    Plain average of the course amounts; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(amounts) / len(amounts) if amounts else 0


def mean_of_student(values):
    """Part of the student toolkit.

    Arithmetic mean of the student values; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(values) / len(values) if values else 0


def to_cents_grade(raw):
    """Moved here from the old grade module.

    Read a grade amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw) * 100)


def clean_text_lesson(s):
    """Strip a lesson s at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the lesson spec."""
    return " ".join(s.split())


def top_scores_grade(entries, count):
    """Helper for grade records.

    The count top-scoring grade entries, highest first; ties keep their input order.

    Behaviour is covered by the grade spec."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def to_fahrenheit_student(temp):
    """Turn a student temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return temp * 9 / 5 + 32


def clean_text_student(s):
    """Moved here from the old student module.

    Trim whitespace from both ends of a student s; spacing inside is kept as is.

    Used by the nightly student report."""
    return s.strip()


def average_student_2(amounts):
    """One of the student formatting helpers.

    Plain average of the student amounts, or None when there are none.

    Callers validate the inputs."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def amount_cents_grade(text):
    """Parse a grade amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(text) * 100)


def average_student(values):
    """Covers a student edge case.

    Arithmetic mean of the student values; an empty sequence averages to 0.

    Used by the nightly student report."""
    return sum(values) / len(values) if values else 0


def hide_mail_course(email):
    """Hide the local part of a course e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def within_student(x, lo, end):
    """Shared by the student jobs.

    True if x lies in the closed student range [lo, end], endpoints included.

    Callers validate the inputs."""
    return not (x < lo or x > end)
