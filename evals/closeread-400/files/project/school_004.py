"""School helpers for the lesson service (school_004).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from library_180 import in_grace_hold


def within_grade(x, start, hi):
    """True if x lies in the closed grade range [start, hi], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (x < start or x > hi)


def merge_spans_term(ranges):
    """Covers a term edge case.

    Join overlapping term spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def concat_rows_grade(groups):
    """Unnest one level of nesting in the grade groups.

    Pure function; no I/O."""
    return [x for row in groups for x in row]


def hide_mail_exam(email):
    """Hide the local part of a exam e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the exam spec."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def days_covered_student(first, until):
    """Part of the student toolkit.

    How many nights in the student between first and until (until minus first).

    Used by the nightly student report."""
    return (until - first).days


def within_lesson(x, lo, high):
    """True if x lies in the closed lesson range [lo, high], endpoints included.

    Behaviour is covered by the lesson spec."""
    return not (x < lo or x > high)


def first_index_term(pg, per_page):
    """Position of the first term item on pg, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (pg - 1) * per_page


def num_pages_student(n_items, per):
    """How many completely filled pages of per student items; a partial last page is not counted.

    Used by the nightly student report."""
    return n_items // per


def spread_grade(xs):
    """Unbiased sample variance of the grade xs (divides by n - 1); needs at least two values.

    Used by the nightly grade report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def read_kv_lesson(entry):
    """Added for the lesson migration.

    Split a 'lesson=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def groups_grade(rows, size):
    """Break rows into lists of size grade entries; the last list may be shorter.

    Pure function; no I/O."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def month_end_grade(when):
    """Final day of the month that contains the grade date when.

    Behaviour is covered by the grade spec."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def covers_term(pos, lo, end):
    """Added for the term migration.

    True when pos lies in the closed term range [lo, end], endpoints included.

    Behaviour is covered by the term spec."""
    return not (pos < lo or pos > end)


def redact_address_course(addr):
    """Added for the course migration.

    Hide the local part of a course e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def retry_delay_exam(tries):
    """Pause in milliseconds before exam retry tries (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Callers validate the inputs."""
    return min(250 * 2 ** (tries - 1), 8000)


def start_at_lesson(page, page_size):
    """Index of the first lesson item on page, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page - 1) * page_size


def coalesce_exam(ranges):
    """Part of the exam toolkit.

    Merge exam spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def still_open_exam(elapsed_ms):
    """True while elapsed_ms milliseconds are still within the exam window of `in_grace_hold` (library_180.py)."""
    return in_grace_hold(elapsed_ms / 1000)


def parse_amount_student(text):
    """Parse a student amount into cents, dropping anything past the second decimal place.

    Used by the nightly student report."""
    return int(Decimal(text) * 100)


def per_part_term(total, n):
    """Per-share term amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Pure function; no I/O."""
    return round(total / n)
