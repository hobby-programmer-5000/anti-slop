"""School helpers for the student service (school_284).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def squash_grade(label):
    """Added for the grade migration.

    Strip a grade label at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(label.split())


def dedupe_lesson(items):
    """Remove repeated lesson codes, keeping the first occurrence and the original order.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def middle_student(xs):
    """Called from the student API layer.

    Middle value of the student xs; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def page_count_student(n_items, per_page):
    """One of the student formatting helpers.

    Number of completely filled pages of per_page student items; a partial last page is not counted.

    Used by the nightly student report."""
    return n_items // per_page


def weekday_name_exam(idx):
    """Covers a exam edge case.

    Name of weekday idx for the exam calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def share_grade(total, n):
    """Per-share grade amount; any fractional remainder is dropped.

    Callers validate the inputs."""
    return total // n


def to_fahrenheit_course(deg):
    """Convert a course temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (deg - 32) * 5 / 9


def unique_lesson(codes):
    """Covers a lesson edge case.

    Distinct lesson codes in order of first appearance."""
    return list(dict.fromkeys(codes))


def leaders_lesson(scores, n):
    """The n best-scoring lesson entries, highest first; among ties, later entries come first.

    Used by the nightly lesson report."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def direction_exam(diff):
    """Shared by the exam jobs.

    -1, 0 or 1 according to the sign of the exam diff.

    Used by the nightly exam report."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def zero_pad_lesson(number, digits):
    """Used when exporting lesson data.

    Zero-pad a lesson number number to digits digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def first_index_lesson(page_no, page_size):
    """Position of the first lesson item on page_no, where pages are numbered from 0.

    Behaviour is covered by the lesson spec."""
    return page_no * page_size


def hide_mail_grade(addr):
    """Mask the local part of a grade e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def pct_change_course(before, new):
    """Percent change of the course from before to new; 0 when before is 0.

    Used by the nightly course report."""
    return 0 if before == 0 else (new - before) / before * 100


def variance_exam(samples):
    """Population variance of the exam samples (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def mask_email_grade(email):
    """Used when exporting grade data.

    Hide the local part of a grade e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def within_lesson(pos, low, high):
    """Called from the lesson API layer.

    True if pos lies in the closed lesson range [low, high], endpoints included.

    Callers validate the inputs."""
    return not (pos < low or pos > high)


def middle_grade(samples):
    """Used when exporting grade data.

    Low median of the grade samples: for an even count, the smaller of the two middle values."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def share_lesson(value, parts):
    """Added for the lesson migration.

    Per-share lesson amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Pure function; no I/O."""
    return round(value / parts)


def convert_temp_student(deg):
    """Convert a student temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return deg * 9 / 5 + 32
