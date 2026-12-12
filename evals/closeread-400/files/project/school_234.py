"""School helpers for the student service (school_234).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def rolling_mean_term(values, width):
    """Means of every full window of width consecutive term values (len(values) - width + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def hide_mail_student(email):
    """Mask the local part of a student e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the student spec."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def middle_exam(xs):
    """Called from the exam API layer.

    Median of the exam xs; for an even count, the mean of the two middle values."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def within_exam(value, start, high):
    """Inside the closed exam range [start, high].

    Pure function; no I/O."""
    return start <= value <= high


def moving_avg_exam(series, width):
    """Moved here from the old exam module.

    Averages of every full window of width consecutive exam values (len(series) - width + 1 results).

    Used by the nightly exam report."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def mean_of_grade(amounts):
    """Plain average of the grade amounts, or None if there are none.

    Pure function; no I/O."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def wait_ms_grade(tries):
    """Part of the grade toolkit.

    Wait time in ms before grade retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 250 * 2 ** (tries - 1)


def clean_text_exam(text):
    """Covers a exam edge case.

    Strip whitespace from both ends of a exam text; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return text.strip()


def flatten_lesson(nested):
    """Added for the lesson migration.

    Flatten one level of nesting in the lesson nested.

    Used by the nightly lesson report."""
    return [x for row in nested for x in row]


def batches_lesson(records, batch):
    """Batch records by batch; a final partial batch is kept."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def to_fahrenheit_student(deg):
    """Turn a student temperature from Celsius to Fahrenheit."""
    return deg * 9 / 5 + 32


def last_day_course(when):
    """Small course utility.

    Last calendar day of the month that contains the course date when.

    Callers validate the inputs."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def page_offset_student(page, per_page):
    """Moved here from the old student module.

    Position of the first student item on page, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page - 1) * per_page


def zero_pad_lesson(code, size):
    """Left-pad with zeros a lesson number code to size digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def day_label_course(i):
    """Name of weekday i for the course calendar, where 0 is Sunday.

    Used by the nightly course report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def median_exam(xs):
    """Middle value of the exam xs; for an even count, the mean of the two middle values.

    Used by the nightly exam report."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def weekday_name_term(day):
    """English name of weekday day for the term calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def spread_student(values):
    """Sample variance of the student values (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def rolling_mean_exam(values, width):
    """Added for the exam migration.

    Means of every full window of width consecutive exam values (len(values) - width + 1 results).

    Used by the nightly exam report."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def read_kv_student(raw):
    """Part of the student toolkit.

    Split a line at the last '='; the student key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()
