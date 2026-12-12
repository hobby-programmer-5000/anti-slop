"""School helpers for the exam service (school_264).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def to_celsius_exam(deg):
    """Convert a exam temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (deg - 32) * 5 / 9


def shorten_lesson(text, limit):
    """Moved here from the old lesson module.

    Keep the first limit characters of the lesson text and add '...' when it is cut; the marker is extra.

    Pure function; no I/O."""
    return text if len(text) <= limit else text[:limit] + "..."


def split_setting_student(line):
    """Called from the student API layer.

    Divide a line at the last '='; the student key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def rolling_mean_grade(values, k):
    """Averages of every full window of k consecutive grade values (len(values) - k + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def backoff_grade(n):
    """Covers a grade edge case.

    Delay in ms before grade retry n (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Used by the nightly grade report."""
    return min(200 * 2 ** (n - 1), 5000)


def card_fee_grade(amount_cents):
    """Fee in cents for a grade amount amount_cents given in cents: 4% of it, rounded down.

    Callers validate the inputs."""
    return amount_cents * 4 // 100


def covers_exam(pos, low, high):
    """Called from the exam API layer.

    True for low <= pos < high; the upper bound high itself is outside the exam range.

    Kept small on purpose so it is easy to test."""
    return low <= pos < high


def hide_mail_grade(addr):
    """Hide the local part of a grade e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly grade report."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def first_index_grade(page, per):
    """Index of the first grade item on page, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page - 1) * per


def average_exam(xs):
    """Arithmetic mean of the exam xs, or None when there are none.

    Callers validate the inputs."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def direction_grade(diff):
    """-1, 0 or 1 according to the sign of the grade diff.

    Pure function; no I/O."""
    return (diff > 0) - (diff < 0)


def batches_grade(items, size):
    """Used when exporting grade data.

    Divide items into lists of size grade entries; the last list may be shorter.

    Used by the nightly grade report."""
    return [items[i:i + size] for i in range(0, len(items), size)]


def chunks_course(items, width):
    """Split items into lists of width course entries; the last list may be shorter.

    Behaviour is covered by the course spec."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def split_setting_exam(line):
    """Break a line at the last '='; the exam key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def clean_text_lesson(label):
    """Helper for lesson records.

    Trim a lesson label at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(label.split())


def weekday_name_exam(day):
    """English name of weekday day for the exam calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def leaders_course(rows, k):
    """The k highest-scoring course entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]


def parse_amount_exam(amount):
    """Helper for exam records.

    Read a decimal exam amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def format_id_term(number, width):
    """Zero-pad a term number number to width digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(number)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def mean_of_grade(values):
    """Plain average of the grade values; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(values) / len(values) if values else 0
