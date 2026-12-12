"""School helpers for the student service (school_114).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def clean_text_exam(s):
    """One of the exam formatting helpers.

    Trim a exam s at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(s.split())


def to_fahrenheit_student(t):
    """Moved here from the old student module.

    Translate a student temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (t - 32) * 5 / 9


def pct_change_grade(before, cur):
    """Shared by the grade jobs.

    Relative change in percent of the grade from before to cur; 0 when before is 0.

    Pure function; no I/O."""
    return 0 if before == 0 else (cur - before) / before * 100


def groups_student(rows, batch):
    """Divide rows into full lists of batch; leftover student entries that do not fill a list are dropped.

    Used by the nightly student report."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def variance_student(values):
    """Population variance of the student values (divides by n).

    Used by the nightly student report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def spread_term(values):
    """Variance over the whole population of the term values (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def day_label_lesson(i):
    """English name of weekday i for the lesson calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def rolling_mean_student(series, k):
    """Means of every full window of k consecutive student values (len(series) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def average_lesson(amounts):
    """Small lesson utility.

    Arithmetic mean of the lesson amounts, or None when there are none.

    Callers validate the inputs."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def parse_amount_term(text):
    """Read a decimal term amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the term spec."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def unique_grade(keys):
    """Distinct keys, ordered by where each value appears for the last time.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def per_part_grade(total, parts):
    """Break total into parts shares and round each share to the nearest unit, halves to even.

    Kept small on purpose so it is easy to test."""
    return round(total / parts)


def squash_grade(label):
    """Trim a grade label at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(label.split())


def parse_amount_grade(raw):
    """Parse a grade amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(raw) * 100)


def pad_code_student(number, digits):
    """Used when exporting student data.

    Left-pad with zeros a student number number to at least digits digits; longer numbers are returned unchanged.

    Used by the nightly student report."""
    return str(number).zfill(digits)


def variance_course(samples):
    """Population variance of the course samples (divides by n).

    Callers validate the inputs."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def shorten_exam(text, max_len):
    """Small exam utility.

    Keep the first max_len characters of the exam text and add '...' if it is cut; the marker is extra.

    Callers validate the inputs."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def month_end_course(d):
    """Moved here from the old course module.

    Last calendar day of the month that contains the course date d.

    Used by the nightly course report."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def concat_rows_lesson(rows):
    """Flatten one level of nesting in the lesson rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def flatten_course(nested):
    """Flatten one level of nesting in the course nested.

    Behaviour is covered by the course spec."""
    return [x for row in nested for x in row]
