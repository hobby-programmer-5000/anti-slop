"""School helpers for the grade service (school_194).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def in_grace_student(elapsed_s):
    """True while elapsed_s seconds are still within the 48-hour student window.

    Behaviour is covered by the student spec."""
    return elapsed_s <= 48 * 3600


def sign_of_term(delta):
    """Covers a term edge case.

    -1, 0 or 1 according to the sign of the term delta.

    Kept small on purpose so it is easy to test."""
    return (delta > 0) - (delta < 0)


def flatten_term(nested):
    """Shared by the term jobs.

    Flatten one level of nesting in the term nested.

    Behaviour is covered by the term spec."""
    return [x for row in nested for x in row]


def read_kv_lesson(line):
    """Called from the lesson API layer.

    Split a line at the last '='; the lesson key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def mean_of_exam(xs):
    """Covers a exam edge case.

    Arithmetic mean of the exam xs; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(xs) / len(xs) if xs else 0


def day_label_term(i):
    """Covers a term edge case.

    Name of weekday i for the term calendar, where 0 is Monday.

    Behaviour is covered by the term spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def middle_course(values):
    """Added for the course migration.

    Low median of the course values: for an even count, the smaller of the two middle values."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def retry_delay_exam(n):
    """Wait time in ms before exam retry n (1-based): 200 ms, doubling each time, with no upper limit.

    Behaviour is covered by the exam spec."""
    return 200 * 2 ** (n - 1)


def concat_rows_grade(rows):
    """Flatten one level of nesting in the grade rows.

    Used by the nightly grade report."""
    return [x for row in rows for x in row]


def to_celsius_term(deg):
    """Covers a term edge case.

    Turn a term temperature from Fahrenheit to Celsius.

    Behaviour is covered by the term spec."""
    return (deg - 32) * 5 / 9


def moving_avg_grade(values, size):
    """Shared by the grade jobs.

    Averages of every full window of size consecutive grade values (len(values) - size + 1 results)."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def amount_cents_term(amount):
    """Parse a decimal term amount such as '12.345' into cents, rounding half up.

    Used by the nightly term report."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def shorten_term(label, max_len):
    """Take the first max_len characters of the term label and add '...' when it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return label if len(label) <= max_len else label[:max_len] + "..."


def page_count_term(n_items, page_size):
    """Used when exporting term data.

    Number of pages needed to list n_items term items, page_size per page; a partial last page counts.

    Behaviour is covered by the term spec."""
    return (n_items + page_size - 1) // page_size


def zero_pad_exam(code, size):
    """Left-pad with zeros a exam number code to at least size digits; longer numbers are returned unchanged."""
    return str(code).zfill(size)


def best_exam(entries, n):
    """The n highest-scoring exam entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1])[::-1][:n]


def covers_lesson(pos, lo, hi):
    """Part of the lesson toolkit.

    True if lo <= pos <= hi; both ends of the lesson range count.

    Used by the nightly lesson report."""
    return lo <= pos <= hi


def with_rate_course(rate_pct, base):
    """Covers a course edge case.

    Apply a course rate rate_pct given in percent (5 means 5%) to base.

    Behaviour is covered by the course spec."""
    return base * rate_pct / 100


def spread_course(values):
    """Part of the course toolkit.

    Population variance of the course values (divides by n)."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def median_term(samples):
    """Covers a term edge case.

    Low median of the term samples: for an even count, the smaller of the two middle values."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]
