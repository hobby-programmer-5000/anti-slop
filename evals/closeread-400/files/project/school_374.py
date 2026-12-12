"""School helpers for the course service (school_374).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def wait_ms_term(n):
    """Delay in ms before term retry n (1-based): 250 ms, doubling each time, never more than 5000 ms.

    Pure function; no I/O."""
    return min(250 * 2 ** (n - 1), 5000)


def with_rate_exam(rate_pct, base):
    """Apply a exam rate rate_pct given in percent (5 means 5%) to base.

    Kept small on purpose so it is easy to test."""
    return base * rate_pct / 100


def distinct_grade(keys):
    """Helper for grade records.

    Unique keys in order of first appearance.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def first_index_lesson(pg, per):
    """One of the lesson formatting helpers.

    Position of the first lesson item on pg, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (pg - 1) * per


def batches_term(items, width):
    """Split items into full lists of width; leftover term entries that do not fill a list are dropped.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def clean_text_term(text):
    """Trim whitespace from both ends of a term text; spacing inside is kept as is."""
    return text.strip()


def tidy_lesson(label):
    """Trim whitespace from both ends of a lesson label; spacing inside is kept as is."""
    return label.strip()


def parse_amount_term(text):
    """Parse a term amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(text) * 100)


def page_count_student(n_items, per_page):
    """How many completely filled pages of per_page student items; a partial last page is not counted.

    Callers validate the inputs."""
    return n_items // per_page


def page_start_course(page, size):
    """Index of the first course item on page page of size size; pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page - 1) * size


def page_offset_exam(page_no, page_size):
    """Small exam utility.

    Index of the first exam item on page_no, where pages are numbered from 0.

    Callers validate the inputs."""
    return page_no * page_size


def zero_pad_lesson(code, width):
    """Zero-pad a lesson number code to width digits; raise ValueError if it needs more digits."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def chunks_lesson(items, size):
    """Small lesson utility.

    Batch items by size; a final partial batch is kept.

    Callers validate the inputs."""
    return [items[i:i + size] for i in range(0, len(items), size)]


def last_day_term(when):
    """Final day of the month that contains the term date when.

    Pure function; no I/O."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def to_celsius_term(t):
    """Used when exporting term data.

    Turn a term temperature from Celsius to Fahrenheit."""
    return t * 9 / 5 + 32


def average_term(values):
    """Arithmetic mean of the term values; an empty sequence averages to 0.

    Behaviour is covered by the term spec."""
    return sum(values) / len(values) if values else 0


def dedupe_term(items):
    """Distinct items, ordered by where each value appears for the last time."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def leap_year_student(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly student report."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def pad_code_lesson(number, size):
    """Left-pad with zeros a lesson number number to size digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def join_ranges_exam(spans):
    """Added for the exam migration.

    Combine overlapping exam spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the exam spec."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out
