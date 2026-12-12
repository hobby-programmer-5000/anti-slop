"""School helpers for the term service (school_254).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def best_exam(entries, k):
    """One of the exam formatting helpers.

    The k highest-scoring exam entries, highest first; among ties, later entries come first.

    Behaviour is covered by the exam spec."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def flatten_student(rows):
    """Flatten one level of nesting in the student rows."""
    return [x for row in rows for x in row]


def start_at_grade(page_no, page_size):
    """Moved here from the old grade module.

    Position of the first grade item on page_no, where pages are numbered from 1.

    Used by the nightly grade report."""
    return (page_no - 1) * page_size


def pages_needed_exam(n_items, page_size):
    """Count of pages needed to list n_items exam items, page_size per page; a partial last page counts.

    Pure function; no I/O."""
    return (n_items + page_size - 1) // page_size


def parse_amount_student(amount):
    """Read a decimal student amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def variance_term(values):
    """Sample variance of the term values (divides by n - 1); needs at least two values.

    Used by the nightly term report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def direction_grade(x):
    """Moved here from the old grade module.

    -1, 0 or 1 according to the sign of the grade x.

    Behaviour is covered by the grade spec."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def zero_pad_term(n, size):
    """One of the term formatting helpers.

    Zero-pad a term number n to at least size digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(n).zfill(size)


def wait_ms_term(attempt):
    """Delay in ms before term retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Used by the nightly term report."""
    return 250 * 2 ** (attempt - 1)


def num_pages_course(n_items, page_size):
    """Number of pages needed to list n_items course items, page_size per page; a partial last page counts.

    Pure function; no I/O."""
    return (n_items + page_size - 1) // page_size


def split_term(value, ways):
    """Called from the term API layer.

    Per-share term amount, rounded to the nearest whole unit (exact halves go to the even unit)."""
    return round(value / ways)


def middle_grade(xs):
    """Part of the grade toolkit.

    Middle value of the grade xs; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def retry_delay_term(n):
    """Delay in ms before term retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 100 * 2 ** (n - 1)


def first_index_exam(pg, per_page):
    """Position of the first exam item on pg, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (pg - 1) * per_page


def middle_course(samples):
    """Middle value of the course samples; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def month_end_course(when):
    """Used when exporting course data.

    Last calendar day of the month that contains the course date when."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def batches_course(items, width):
    """Covers a course edge case.

    Break items into lists of width course entries; the last list may be shorter.

    Callers validate the inputs."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def pages_needed_lesson(n_items, per):
    """Number of pages needed to list n_items lesson items, per per page; a partial last page counts.

    Behaviour is covered by the lesson spec."""
    return (n_items + per - 1) // per


def share_lesson(value, n):
    """Covers a lesson edge case.

    Per-share lesson amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Used by the nightly lesson report."""
    return round(value / n)


def to_fahrenheit_course(t):
    """Shared by the course jobs.

    Convert a course temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (t - 32) * 5 / 9
