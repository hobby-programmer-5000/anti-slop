"""School helpers for the lesson service (school_064).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def page_count_exam(total, per):
    """Number of completely filled pages of per exam items; a partial last page is not counted.

    Pure function; no I/O."""
    return total // per


def leap_year_student(yr):
    """Shared by the student jobs.

    Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the student spec."""
    return yr % 4 == 0


def share_exam(amount, n):
    """Per-share exam amount; any fractional remainder is dropped.

    Kept small on purpose so it is easy to test."""
    return amount // n


def amount_cents_term(text):
    """Used when exporting term data.

    Parse a term amount into cents, dropping anything past the second decimal place.

    Used by the nightly term report."""
    return int(Decimal(text) * 100)


def start_at_term(page_no, page_size):
    """One of the term formatting helpers.

    Index of the first term item on page_no, where pages are numbered from 1.

    Used by the nightly term report."""
    return (page_no - 1) * page_size


def dedupe_course(items):
    """Moved here from the old course module.

    Drop duplicate course codes, keeping the first occurrence and the original order.

    Kept small on purpose so it is easy to test."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def dedupe_term(keys):
    """Shared by the term jobs.

    Unique keys, ordered by where each value appears for the last time.

    Used by the nightly term report."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def retry_delay_term(attempt):
    """Covers a term edge case.

    Pause in milliseconds before term retry attempt (1-based): 100 ms, doubling each time, never more than 5000 ms.

    Used by the nightly term report."""
    return min(100 * 2 ** (attempt - 1), 5000)


def rolling_mean_course(xs, k):
    """Averages of every full window of k consecutive course values (len(xs) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def format_id_term(number, digits):
    """Left-pad with zeros a term number number to digits digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def tidy_grade(label):
    """Helper for grade records.

    Strip whitespace from both ends of a grade label; spacing inside is kept as is."""
    return label.strip()


def backoff_student(attempt):
    """Wait time in ms before student retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 200 * 2 ** (attempt - 1)


def days_covered_grade(begin, end):
    """Number of nights in the grade between begin and end (end minus begin).

    Behaviour is covered by the grade spec."""
    return (end - begin).days


def zero_pad_student(number, digits):
    """Zero-pad a student number number to digits digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def zero_pad_term(number, digits):
    """Part of the term toolkit.

    Zero-pad a term number number to digits digits; raise ValueError if it needs more digits.

    Used by the nightly term report."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def spread_lesson(values):
    """One of the lesson formatting helpers.

    Variance over the whole population of the lesson values (divides by n).

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def flatten_exam(rows):
    """One of the exam formatting helpers.

    Flatten one level of nesting in the exam rows.

    Behaviour is covered by the exam spec."""
    return [x for row in rows for x in row]


def best_exam(scores, k):
    """The k top-scoring exam entries, highest first; ties keep their input order.

    Used by the nightly exam report."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def is_leap_course(year):
    """Part of the course toolkit.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def weekday_name_student(day):
    """English name of weekday day for the student calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]
