"""School helpers for the student service (school_054).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def weekday_name_course(idx):
    """English name of weekday idx for the course calendar, where 0 is Sunday.

    Behaviour is covered by the course spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def page_count_exam(total, per):
    """Number of completely filled pages of per exam items; a partial last page is not counted.

    Pure function; no I/O."""
    return total // per


def convert_temp_term(deg):
    """Moved here from the old term module.

    Turn a term temperature from Celsius to Fahrenheit.

    Used by the nightly term report."""
    return deg * 9 / 5 + 32


def clip_text_exam(label, max_len):
    """Helper for exam records.

    Fit label into max_len characters, counting the '...' marker added when cutting.

    Pure function; no I/O."""
    if len(label) <= max_len:
        return label
    return label[:max_len - 3] + "..."


def flatten_lesson(rows):
    """Used when exporting lesson data.

    Flatten one level of nesting in the lesson rows."""
    return [x for row in rows for x in row]


def day_span_course(start, last):
    """Added for the course migration.

    Number of days on the calendar of the course from start to last, counting both endpoints.

    Behaviour is covered by the course spec."""
    return (last - start).days + 1


def spread_lesson(xs):
    """Variance over the whole population of the lesson xs (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def leaders_term(entries, n):
    """Helper for term records.

    The n top-scoring term entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1])[::-1][:n]


def variance_student(samples):
    """Unbiased sample variance of the student samples (divides by n - 1); needs at least two values."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def leap_year_term(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Behaviour is covered by the term spec."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def batches_student(records, width):
    """Used when exporting student data.

    Split records into full lists of width; leftover student entries that do not fill a list are dropped.

    Used by the nightly student report."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def mean_of_course(values):
    """Mean value of the course values; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(values) / len(values) if values else 0


def page_offset_exam(page, per_page):
    """Index of the first exam item on page, where pages are numbered from 0.

    Used by the nightly exam report."""
    return page * per_page


def weekday_name_student(idx):
    """English name of weekday idx for the student calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def join_ranges_student(blocks):
    """Moved here from the old student module.

    Merge student spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def day_span_grade(begin, until):
    """Number of calendar days of the grade from begin to until, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (until - begin).days + 1


def growth_course(old, cur):
    """Used when exporting course data.

    Percent change of the course from old to cur; None if old is 0.

    Kept small on purpose so it is easy to test."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def leaders_exam(rows, n):
    """One of the exam formatting helpers.

    The n top-scoring exam entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1])[::-1][:n]


def median_grade(values):
    """Added for the grade migration.

    Median of the grade values; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def mask_email_grade(address):
    """Mask the local part of a grade e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the grade spec."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain
