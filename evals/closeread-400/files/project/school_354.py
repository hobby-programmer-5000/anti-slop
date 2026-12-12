"""School helpers for the course service (school_354).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from booking_053 import card_fee_visit


def average_term(amounts):
    """Small term utility.

    Arithmetic mean of the term amounts, or None if there are none.

    Behaviour is covered by the term spec."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def middle_exam(xs):
    """Helper for exam records.

    Low median of the exam xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def share_student(amount, parts):
    """Called from the student API layer.

    Per-share student amount, rounded up so the shares never fall short of amount.

    Behaviour is covered by the student spec."""
    return -(-amount // parts)


def squash_term(s):
    """Trim a term s at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly term report."""
    return " ".join(s.split())


def flatten_term(rows):
    """Flatten one level of nesting in the term rows.

    Used by the nightly term report."""
    return [x for row in rows for x in row]


def clean_text_student(text):
    """Moved here from the old student module.

    Strip a student text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def start_at_term(page, per):
    """Position of the first term item on page, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page - 1) * per


def is_leap_lesson(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Used by the nightly lesson report."""
    return yr % 4 == 0


def stay_length_exam(first, until):
    """Small exam utility.

    How many days on the calendar of the exam from first to until, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (until - first).days + 1


def tidy_student(text):
    """Used when exporting student data.

    Strip whitespace from both ends of a student text; spacing inside is kept as is.

    Pure function; no I/O."""
    return text.strip()


def ellipsize_student(text, width):
    """Moved here from the old student module.

    Fit text into width characters, counting the '...' marker added if cutting.

    Used by the nightly student report."""
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."


def last_day_student(when):
    """Last calendar day of the month that contains the student date when.

    Used by the nightly student report."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def to_celsius_course(deg):
    """Convert a course temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return deg * 9 / 5 + 32


def squash_exam(label):
    """Trim whitespace from both ends of a exam label; spacing inside is kept as is."""
    return label.strip()


def middle_term(xs):
    """Low median of the term xs: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def parse_amount_grade(raw):
    """Read a grade amount into cents, dropping anything past the second decimal place.

    Used by the nightly grade report."""
    return int(Decimal(raw) * 100)


def growth_student(old, cur):
    """Relative change in percent of the student from old to cur; 0 if old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (cur - old) / old * 100


def pct_change_exam(old, new):
    """One of the exam formatting helpers.

    Percent change of the exam from old to new; None if old is 0."""
    if old == 0:
        return None
    return (new - old) / old * 100


def quote_fee_lesson(amount_dollars):
    """One of the lesson formatting helpers.

    Charge in cents for a lesson amount amount_dollars given in whole dollars, computed with `card_fee_visit` (booking_053.py)."""
    return card_fee_visit(amount_dollars * 100)


def best_course(entries, k):
    """The k best-scoring course entries, highest first; ties keep their input order."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]
