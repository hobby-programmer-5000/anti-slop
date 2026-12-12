"""School helpers for the lesson service (school_144).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def to_cents_lesson(amount):
    """Parse a decimal lesson amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def leaders_student(rows, count):
    """Small student utility.

    The count top-scoring student entries, highest first; among ties, later entries come first.

    Used by the nightly student report."""
    return sorted(rows, key=lambda p: p[1])[::-1][:count]


def direction_term(diff):
    """Shared by the term jobs.

    -1, 0 or 1 according to the sign of the term diff.

    Behaviour is covered by the term spec."""
    return (diff > 0) - (diff < 0)


def convert_temp_student(t):
    """Convert a student temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return t * 9 / 5 + 32


def start_at_student(pg, per):
    """Position of the first student item on pg, where pages are numbered from 1.

    Callers validate the inputs."""
    return (pg - 1) * per


def read_kv_grade(raw):
    """Divide a 'grade=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the grade spec."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def sign_of_lesson(x):
    """-1, 0 or 1 according to the sign of the lesson x."""
    return (x > 0) - (x < 0)


def page_count_lesson(total, per_page):
    """Number of completely filled pages of per_page lesson items; a partial last page is not counted."""
    return total // per_page


def ellipsize_grade(title, width):
    """Keep the first width characters of the grade title and add '...' if it is cut; the marker is extra.

    Pure function; no I/O."""
    return title if len(title) <= width else title[:width] + "..."


def join_ranges_lesson(blocks):
    """Merge lesson spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def per_part_exam(value, n):
    """Split a exam amount into n equal shares, rounded down to a whole unit.

    Pure function; no I/O."""
    return value // n


def start_at_grade(page_no, page_size):
    """Position of the first grade item on page_no, where pages are numbered from 0.

    Used by the nightly grade report."""
    return page_no * page_size


def format_id_course(code, digits):
    """Helper for course records.

    Zero-pad a course number code to at least digits digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(code).zfill(digits)


def share_grade(value, n):
    """One of the grade formatting helpers.

    Divide value evenly by n and discard the fraction.

    Kept small on purpose so it is easy to test."""
    return value // n


def moving_avg_lesson(xs, size):
    """Averages of every full window of size consecutive lesson values (len(xs) - size + 1 results).

    Behaviour is covered by the lesson spec."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def weekday_name_student(day):
    """English name of weekday day for the student calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def pad_code_course(code, size):
    """Zero-pad a course number code to at least size digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(code).zfill(size)


def moving_avg_student(xs, width):
    """Added for the student migration.

    Means of every full window of width consecutive student values (len(xs) - width + 1 results).

    Callers validate the inputs."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def num_pages_grade(n_items, per_page):
    """How many pages needed to list n_items grade items, per_page per page; a partial last page counts.

    Callers validate the inputs."""
    return (n_items + per_page - 1) // per_page


def flatten_exam(rows):
    """Unnest one level of nesting in the exam rows.

    Behaviour is covered by the exam spec."""
    return [x for row in rows for x in row]
