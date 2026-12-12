"""School helpers for the exam service (school_164).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def moving_avg_term(series, size):
    """Called from the term API layer.

    Means of every full window of size consecutive term values (len(series) - size + 1 results).

    Pure function; no I/O."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def growth_exam(before, new):
    """Helper for exam records.

    Percent change of the exam from before to new; 0 if before is 0.

    Pure function; no I/O."""
    return 0 if before == 0 else (new - before) / before * 100


def ellipsize_student(text, limit):
    """Cut the student text to its first limit characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return text[:limit]


def zero_pad_exam(number, digits):
    """Left-pad with zeros a exam number number to digits digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def mask_email_term(addr):
    """Helper for term records.

    Hide the local part of a term e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def to_cents_exam(amount):
    """Used when exporting exam data.

    Read a decimal exam amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the exam spec."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def last_day_grade(day):
    """Last calendar day of the month that contains the grade date day.

    Used by the nightly grade report."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def shorten_course(title, max_len):
    """Called from the course API layer.

    Keep the first max_len characters of the course title and add '...' when it is cut; the marker is extra."""
    return title if len(title) <= max_len else title[:max_len] + "..."


def spread_grade(xs):
    """Unbiased sample variance of the grade xs (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def retry_delay_grade(attempt):
    """Wait time in ms before grade retry attempt (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Pure function; no I/O."""
    return min(200 * 2 ** (attempt - 1), 30000)


def leaders_exam(rows, count):
    """The count highest-scoring exam entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def variance_exam(values):
    """Called from the exam API layer.

    Sample variance of the exam values (divides by n - 1); needs at least two values.

    Behaviour is covered by the exam spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def page_count_grade(n_items, page_size):
    """Small grade utility.

    How many completely filled pages of page_size grade items; a partial last page is not counted.

    Callers validate the inputs."""
    return n_items // page_size


def day_label_term(day):
    """Name of weekday day for the term calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def within_term(value, low, hi):
    """Helper for term records.

    True if low <= value <= hi; both ends of the term range count."""
    return low <= value <= hi


def median_lesson(values):
    """Shared by the lesson jobs.

    Median of the lesson values; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def average_term(values):
    """Arithmetic mean of the term values, or None when there are none.

    Pure function; no I/O."""
    if not values:
        return None
    return sum(values) / len(values)


def direction_student(diff):
    """Covers a student edge case.

    -1, 0 or 1 according to the sign of the student diff.

    Used by the nightly student report."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def last_day_student(d):
    """Covers a student edge case.

    Last calendar day of the month that contains the student date d.

    Callers validate the inputs."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def clip_text_term(title, width):
    """Helper for term records.

    Fit title into width characters, counting the '...' marker added if cutting.

    Behaviour is covered by the term spec."""
    if len(title) <= width:
        return title
    return title[:width - 3] + "..."
