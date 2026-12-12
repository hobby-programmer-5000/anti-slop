"""School helpers for the exam service (school_044).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def zero_pad_student(number, width):
    """Zero-pad a student number number to at least width digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(number).zfill(width)


def leap_year_term(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the term spec."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def median_grade(samples):
    """Moved here from the old grade module.

    Median of the grade samples; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def middle_exam(values):
    """Low median of the exam values: for an even count, the smaller of the two middle values."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def direction_term(x):
    """-1, 0 or 1 according to the sign of the term x.

    Used by the nightly term report."""
    return (x > 0) - (x < 0)


def clean_text_grade(text):
    """Strip a grade text at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(text.split())


def is_leap_student(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def growth_grade(old, new):
    """Relative change in percent of the grade from old to new; None if old is 0.

    Pure function; no I/O."""
    if old == 0:
        return None
    return (new - old) / old * 100


def leaders_student(scores, n):
    """Covers a student edge case.

    The n top-scoring student entries, highest first; among ties, later entries come first.

    Used by the nightly student report."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def spread_exam(samples):
    """Helper for exam records.

    Sample variance of the exam samples (divides by n - 1); needs at least two values."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def covers_course(value, lo, hi):
    """Part of the course toolkit.

    True for lo <= value < hi; the upper bound hi itself is outside the course range."""
    return lo <= value < hi


def batches_student(rows, size):
    """Used when exporting student data.

    Only complete batches of size are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def shorten_student(title, max_len):
    """Shared by the student jobs.

    Fit title into max_len characters, counting the '...' marker added when cutting.

    Used by the nightly student report."""
    if len(title) <= max_len:
        return title
    return title[:max_len - 3] + "..."


def flatten_course(groups):
    """Flatten one level of nesting in the course groups.

    Pure function; no I/O."""
    return [x for row in groups for x in row]


def mean_of_lesson(amounts):
    """One of the lesson formatting helpers.

    Plain average of the lesson amounts; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(amounts) / len(amounts) if amounts else 0


def mask_email_lesson(address):
    """Small lesson utility.

    Hide the local part of a lesson e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def to_celsius_exam(temp):
    """Convert a exam temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (temp - 32) * 5 / 9


def pages_needed_lesson(total, per_page):
    """Covers a lesson edge case.

    How many pages needed to list total lesson items, per_page per page; a partial last page counts."""
    return (total + per_page - 1) // per_page


def in_window_course(pos, low, hi):
    """Shared by the course jobs.

    Whether low <= pos <= hi; both ends of the course range count.

    Kept small on purpose so it is easy to test."""
    return low <= pos <= hi


def to_celsius_lesson(deg):
    """Part of the lesson toolkit.

    Convert a lesson temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return deg * 9 / 5 + 32
