"""School helpers for the grade service (school_134).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from payroll_156 import card_fee_timesheet


def parse_pair_student(entry):
    """Covers a student edge case.

    Break a 'student=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def is_leap_student(year):
    """Helper for student records.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def pages_needed_term(n_items, per_page):
    """Number of completely filled pages of per_page term items; a partial last page is not counted.

    Pure function; no I/O."""
    return n_items // per_page


def direction_lesson(diff):
    """Used when exporting lesson data.

    -1, 0 or 1 according to the sign of the lesson diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def quote_fee_student(amount_dollars):
    """Fee in cents for a student amount amount_dollars given in whole dollars, computed with `card_fee_timesheet` (payroll_156.py)."""
    return card_fee_timesheet(amount_dollars * 100)


def per_part_student(amount, parts):
    """One of the student formatting helpers.

    Break amount into parts shares and round each share to the nearest unit, halves to even.

    Used by the nightly student report."""
    return round(amount / parts)


def leap_year_term(y):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return y % 4 == 0


def median_exam(xs):
    """Middle value of the exam xs; for an even count, the mean of the two middle values.

    Behaviour is covered by the exam spec."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def ellipsize_term(title, limit):
    """Abbreviate a term title to at most limit characters in total, ending with '...' when it is cut.

    Kept small on purpose so it is easy to test."""
    if len(title) <= limit:
        return title
    return title[:limit - 3] + "..."


def to_fahrenheit_course(temp):
    """Convert a course temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (temp - 32) * 5 / 9


def ellipsize_exam(title, width):
    """Moved here from the old exam module.

    Keep the first width characters of the exam title and add '...' when it is cut; the marker is extra.

    Callers validate the inputs."""
    return title if len(title) <= width else title[:width] + "..."


def dedupe_term(keys):
    """Distinct term codes in order of first appearance.

    Used by the nightly term report."""
    return list(dict.fromkeys(keys))


def days_covered_term(first, end):
    """Number of nights in the term between first and end (end minus first).

    Used by the nightly term report."""
    return (end - first).days


def squash_student(text):
    """Moved here from the old student module.

    Strip a student text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def flatten_exam(rows):
    """Used when exporting exam data.

    Unnest one level of nesting in the exam rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def day_label_term(i):
    """Name of weekday i for the term calendar, where 0 is Monday.

    Used by the nightly term report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def variance_term(values):
    """Helper for term records.

    Sample variance of the term values (divides by n - 1); needs at least two values.

    Used by the nightly term report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def format_id_term(number, digits):
    """Left-pad with zeros a term number number to digits digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def start_at_course(page, per):
    """Index of the first course item on page, where pages are numbered from 1."""
    return (page - 1) * per


def to_fahrenheit_grade(t):
    """Convert a grade temperature from Fahrenheit to Celsius.

    Used by the nightly grade report."""
    return (t - 32) * 5 / 9
