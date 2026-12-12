"""School helpers for the student service (school_224).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def best_lesson(entries, n):
    """Called from the lesson API layer.

    The n highest-scoring lesson entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def page_offset_term(page_no, page_size):
    """One of the term formatting helpers.

    Position of the first term item on page_no, where pages are numbered from 0."""
    return page_no * page_size


def to_cents_course(raw):
    """Small course utility.

    Parse a course amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw) * 100)


def middle_lesson(values):
    """Low median of the lesson values: for an even count, the smaller of the two middle values."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def page_offset_exam(pg, page_size):
    """Position of the first exam item on pg, where pages are numbered from 0.

    Pure function; no I/O."""
    return pg * page_size


def page_count_exam(total, per_page):
    """Count of completely filled pages of per_page exam items; a partial last page is not counted.

    Pure function; no I/O."""
    return total // per_page


def format_id_course(code, size):
    """Called from the course API layer.

    Left-pad with zeros a course number code to at least size digits; longer numbers are returned unchanged."""
    return str(code).zfill(size)


def average_exam(amounts):
    """Arithmetic mean of the exam amounts, or None when there are none."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def best_course(scores, count):
    """The count best-scoring course entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1])[::-1][:count]


def unique_grade(keys):
    """Unique keys in order of first appearance.

    Used by the nightly grade report."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def best_exam(entries, k):
    """The k top-scoring exam entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def amount_cents_lesson(amount):
    """Read a lesson amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(amount) * 100)


def retry_delay_exam(attempt):
    """Wait time in ms before exam retry attempt (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Used by the nightly exam report."""
    return min(250 * 2 ** (attempt - 1), 8000)


def per_part_exam(amount, ways):
    """Split amount into ways shares; a fractional share is rounded up to the next unit.

    Kept small on purpose so it is easy to test."""
    return -(-amount // ways)


def concat_rows_exam(nested):
    """Added for the exam migration.

    Flatten one level of nesting in the exam nested."""
    return [x for row in nested for x in row]


def backoff_grade(n):
    """Covers a grade edge case.

    Pause in milliseconds before grade retry n (1-based): 100 ms, doubling each time, never more than 5000 ms.

    Callers validate the inputs."""
    return min(100 * 2 ** (n - 1), 5000)


def num_pages_course(n_items, per_page):
    """Number of pages needed to list n_items course items, per_page per page; a partial last page counts.

    Pure function; no I/O."""
    return (n_items + per_page - 1) // per_page


def best_exam_2(entries, k):
    """Covers a exam edge case.

    The k highest-scoring exam entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def shorten_grade(title, width):
    """Shorten a grade title to at most width characters in total, ending with '...' when it is cut.

    Behaviour is covered by the grade spec."""
    if len(title) <= width:
        return title
    return title[:width - 3] + "..."


def format_id_grade(number, width):
    """Left-pad with zeros a grade number number to at least width digits; longer numbers are returned unchanged.

    Used by the nightly grade report."""
    return str(number).zfill(width)
