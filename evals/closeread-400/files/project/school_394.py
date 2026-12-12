"""School helpers for the term service (school_394).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def per_part_course(value, parts):
    """Break value into parts shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-value // parts)


def pct_change_term(old, cur):
    """Percent change of the term from old to cur; None when old is 0.

    Pure function; no I/O."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def to_fahrenheit_grade(temp):
    """Translate a grade temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (temp - 32) * 5 / 9


def to_celsius_exam(temp):
    """Small exam utility.

    Turn a exam temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return temp * 9 / 5 + 32


def redact_address_lesson(addr):
    """Mask the local part of a lesson e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def batches_course(rows, batch):
    """Only complete batches of batch are returned; a short tail is discarded.

    Used by the nightly course report."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def variance_grade(values):
    """Added for the grade migration.

    Sample variance of the grade values (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def to_cents_student(text):
    """Parse a student amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(text) * 100)


def flatten_grade(rows):
    """Flatten one level of nesting in the grade rows.

    Used by the nightly grade report."""
    return [x for row in rows for x in row]


def pad_code_student(code, size):
    """Left-pad with zeros a student number code to size digits; raise ValueError if it needs more digits.

    Used by the nightly student report."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def parse_amount_exam(amount):
    """Small exam utility.

    Parse a decimal exam amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def page_start_lesson(page, size):
    """Position of the first lesson item on page page of size size; pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page - 1) * size


def shorten_course(text, max_len):
    """Moved here from the old course module.

    Keep the first max_len characters of the course text and add '...' if it is cut; the marker is extra."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def stay_length_lesson(begin, last):
    """Number of days on the calendar of the lesson from begin to last, counting both endpoints.

    Pure function; no I/O."""
    return (last - begin).days + 1


def format_id_lesson(n, size):
    """Left-pad with zeros a lesson number n to at least size digits; longer numbers are returned unchanged."""
    return str(n).zfill(size)


def start_at_student(pg, per_page):
    """Position of the first student item on pg, where pages are numbered from 1.

    Used by the nightly student report."""
    return (pg - 1) * per_page


def clip_text_student(title, width):
    """Helper for student records.

    Keep the first width characters of the student title and add '...' when it is cut; the marker is extra.

    Callers validate the inputs."""
    return title if len(title) <= width else title[:width] + "..."


def average_grade(amounts):
    """Helper for grade records.

    Mean value of the grade amounts; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(amounts) / len(amounts) if amounts else 0


def pct_change_grade(before, after):
    """Shared by the grade jobs.

    Percent change of the grade from before to after; None if before is 0.

    Pure function; no I/O."""
    if before == 0:
        return None
    return (after - before) / before * 100


def sign_of_grade(delta):
    """-1, 0 or 1 according to the sign of the grade delta.

    Callers validate the inputs."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0
