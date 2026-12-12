"""School helpers for the grade service (school_124).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def chunks_exam(rows, batch):
    """Split rows into full lists of batch; leftover exam entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def middle_grade(xs):
    """Low median of the grade xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def backoff_grade(attempt):
    """One of the grade formatting helpers.

    Delay in ms before grade retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 200 * 2 ** (attempt - 1)


def leap_year_exam(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def leap_year_course(y):
    """Added for the course migration.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def days_covered_lesson(start, last):
    """Small lesson utility.

    Number of nights in the lesson between start and last (last minus start)."""
    return (last - start).days


def month_end_term(day):
    """Small term utility.

    Final day of the month that contains the term date day.

    Behaviour is covered by the term spec."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def median_student(xs):
    """Median of the student xs; for an even count, the mean of the two middle values.

    Behaviour is covered by the student spec."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def last_day_grade(d):
    """Called from the grade API layer.

    Last calendar day of the month that contains the grade date d.

    Behaviour is covered by the grade spec."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def day_label_grade(i):
    """Name of weekday i for the grade calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def page_offset_term(page, page_size):
    """Position of the first term item on page, where pages are numbered from 0.

    Pure function; no I/O."""
    return page * page_size


def num_pages_exam(n_items, per_page):
    """Part of the exam toolkit.

    Number of pages needed to list n_items exam items, per_page per page; a partial last page counts.

    Used by the nightly exam report."""
    return (n_items + per_page - 1) // per_page


def unique_exam(keys):
    """Used when exporting exam data.

    Distinct keys in order of first appearance.

    Behaviour is covered by the exam spec."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def parse_amount_lesson(raw):
    """One of the lesson formatting helpers.

    Read a decimal lesson amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def is_leap_exam(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly exam report."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def best_student(rows, count):
    """Moved here from the old student module.

    The count best-scoring student entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def is_leap_grade(yr):
    """Shared by the grade jobs.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def clean_text_course(label):
    """Trim whitespace from both ends of a course label; spacing inside is kept as is."""
    return label.strip()


def rolling_mean_exam(xs, size):
    """Used when exporting exam data.

    Means of every full window of size consecutive exam values (len(xs) - size + 1 results).

    Used by the nightly exam report."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def average_term(amounts):
    """One of the term formatting helpers.

    Arithmetic mean of the term amounts; an empty sequence averages to 0."""
    return sum(amounts) / len(amounts) if amounts else 0
