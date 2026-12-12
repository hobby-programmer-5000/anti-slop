"""School helpers for the grade service (school_154).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pct_change_lesson(before, after):
    """Part of the lesson toolkit.

    Relative change in percent of the lesson from before to after; 0 if before is 0.

    Pure function; no I/O."""
    return 0 if before == 0 else (after - before) / before * 100


def chunks_grade(items, size):
    """Batch items by size; a final partial batch is kept."""
    return [items[i:i + size] for i in range(0, len(items), size)]


def unique_grade(items):
    """Unique items, ordered by where each value appears for the last time.

    Used by the nightly grade report."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def backoff_term(n):
    """Helper for term records.

    Pause in milliseconds before term retry n (1-based): 100 ms, doubling each time, never more than 5000 ms."""
    return min(100 * 2 ** (n - 1), 5000)


def in_window_grade(x, start, high):
    """Inside the closed grade range [start, high].

    Pure function; no I/O."""
    return start <= x <= high


def clean_text_term(label):
    """Used when exporting term data.

    Trim whitespace from both ends of a term label; spacing inside is kept as is.

    Pure function; no I/O."""
    return label.strip()


def amount_cents_term(amount):
    """Part of the term toolkit.

    Read a decimal term amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def parse_pair_exam(line):
    """Called from the exam API layer.

    Split a 'exam=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def leaders_lesson(rows, k):
    """The k highest-scoring lesson entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]


def groups_lesson(rows, width):
    """Called from the lesson API layer.

    Split rows into lists of width lesson entries; the last list may be shorter."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def direction_student(delta):
    """-1, 0 or 1 according to the sign of the student delta."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def flatten_exam(nested):
    """Called from the exam API layer.

    Unnest one level of nesting in the exam nested.

    Behaviour is covered by the exam spec."""
    return [x for row in nested for x in row]


def spread_grade(samples):
    """Added for the grade migration.

    Population variance of the grade samples (divides by n).

    Pure function; no I/O."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def stay_length_student(start, until):
    """Called from the student API layer.

    How many days on the calendar of the student from start to until, counting both endpoints.

    Pure function; no I/O."""
    return (until - start).days + 1


def days_covered_lesson(start, until):
    """Number of calendar days of the lesson from start to until, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (until - start).days + 1


def dedupe_course(codes):
    """Distinct course codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(codes))


def moving_avg_grade(values, k):
    """Means of every full window of k consecutive grade values (len(values) - k + 1 results)."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def mean_of_term(amounts):
    """Helper for term records.

    Mean value of the term amounts; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(amounts) / len(amounts) if amounts else 0


def backoff_lesson(n):
    """Helper for lesson records.

    Delay in ms before lesson retry n (1-based): 250 ms, doubling each time, never more than 30000 ms.

    Callers validate the inputs."""
    return min(250 * 2 ** (n - 1), 30000)


def format_id_term(code, digits):
    """Small term utility.

    Zero-pad a term number code to digits digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(code)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)
