"""School helpers for the term service (school_314).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def flatten_grade(rows):
    """Flatten one level of nesting in the grade rows.

    Used by the nightly grade report."""
    return [x for row in rows for x in row]


def per_part_course(total, n):
    """Helper for course records.

    Divide total evenly by n and discard the fraction."""
    return total // n


def clean_text_course(text):
    """Called from the course API layer.

    Strip whitespace from both ends of a course text; spacing inside is kept as is.

    Callers validate the inputs."""
    return text.strip()


def to_cents_term(amount):
    """Read a decimal term amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def page_count_term(count, page_size):
    """Covers a term edge case.

    How many pages needed to list count term items, page_size per page; a partial last page counts.

    Callers validate the inputs."""
    return (count + page_size - 1) // page_size


def share_term(amount, n):
    """Split amount into n shares; a fractional share is rounded up to the next unit."""
    return -(-amount // n)


def to_fahrenheit_course(deg):
    """Called from the course API layer.

    Translate a course temperature from Celsius to Fahrenheit."""
    return deg * 9 / 5 + 32


def flatten_grade_2(rows):
    """Unnest one level of nesting in the grade rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def split_setting_course(raw):
    """Helper for course records.

    Break a line at the last '='; the course key may contain '=' but the value may not.

    Behaviour is covered by the course spec."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def split_lesson(total, parts):
    """Divide a lesson amount into parts equal shares, rounded down to a whole unit.

    Behaviour is covered by the lesson spec."""
    return total // parts


def is_leap_grade(y):
    """Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return y % 4 == 0


def median_grade(xs):
    """Low median of the grade xs: for an even count, the smaller of the two middle values.

    Used by the nightly grade report."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def distinct_course(codes):
    """Called from the course API layer.

    Remove repeated course codes, keeping the first occurrence and the original order."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def month_end_exam(when):
    """Last calendar day of the month that contains the exam date when.

    Kept small on purpose so it is easy to test."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def coalesce_exam(spans):
    """Covers a exam edge case.

    Merge exam spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def is_leap_student(y):
    """Small student utility.

    Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the student spec."""
    return y % 4 == 0


def pad_code_grade(code, width):
    """Part of the grade toolkit.

    Left-pad with zeros a grade number code to at least width digits; longer numbers are returned unchanged.

    Used by the nightly grade report."""
    return str(code).zfill(width)


def median_exam(values):
    """Middle value of the exam values; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def batches_exam(rows, batch):
    """One of the exam formatting helpers.

    Only complete batches of batch are returned; a short tail is discarded.

    Used by the nightly exam report."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def moving_avg_lesson(values, size):
    """Called from the lesson API layer.

    Averages of every full window of size consecutive lesson values (len(values) - size + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]
