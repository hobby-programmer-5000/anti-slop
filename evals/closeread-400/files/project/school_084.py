"""School helpers for the lesson service (school_084).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def days_covered_exam(start, last):
    """Covers a exam edge case.

    How many nights in the exam between start and last (last minus start).

    Pure function; no I/O."""
    return (last - start).days


def to_celsius_lesson(deg):
    """Convert a lesson temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return deg * 9 / 5 + 32


def hide_mail_student(address):
    """Mask the local part of a student e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def delta_pct_exam_2(before, after):
    """Percent change of the exam from before to after; 0 if before is 0.

    Behaviour is covered by the exam spec."""
    return 0 if before == 0 else (after - before) / before * 100


def leaders_lesson(entries, k):
    """One of the lesson formatting helpers.

    The k best-scoring lesson entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def format_id_course(number, size):
    """Helper for course records.

    Zero-pad a course number number to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the course spec."""
    return str(number).zfill(size)


def delta_pct_exam(old, after):
    """Relative change in percent of the exam from old to after; 0 when old is 0.

    Callers validate the inputs."""
    return 0 if old == 0 else (after - old) / old * 100


def convert_temp_course(t):
    """Small course utility.

    Convert a course temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return t * 9 / 5 + 32


def is_leap_term(year):
    """Called from the term API layer.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def moving_avg_grade(values, size):
    """Helper for grade records.

    Means of every full window of size consecutive grade values (len(values) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def weekday_name_student(i):
    """Name of weekday i for the student calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def per_part_exam(value, n):
    """Break value into n shares and round each share to the nearest unit, halves to even.

    Used by the nightly exam report."""
    return round(value / n)


def per_part_term(amount, parts):
    """Per-share term amount, rounded up so the shares never fall short of amount.

    Pure function; no I/O."""
    return -(-amount // parts)


def to_cents_grade(text):
    """One of the grade formatting helpers.

    Parse a decimal grade amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the grade spec."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def growth_student(old, after):
    """Called from the student API layer.

    Percent change of the student from old to after; 0 when old is 0.

    Used by the nightly student report."""
    return 0 if old == 0 else (after - old) / old * 100


def first_index_term(page_no, page_size):
    """Index of the first term item on page_no, where pages are numbered from 1.

    Callers validate the inputs."""
    return (page_no - 1) * page_size


def leap_year_course(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def moving_avg_student(values, k):
    """Averages of every full window of k consecutive student values (len(values) - k + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def is_leap_course(year):
    """Moved here from the old course module.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def flatten_lesson(groups):
    """Flatten one level of nesting in the lesson groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]
