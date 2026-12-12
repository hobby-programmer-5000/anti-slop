"""School helpers for the grade service (school_274).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leaders_course(entries, k):
    """The k top-scoring course entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def rolling_mean_lesson(values, width):
    """Means of every full window of width consecutive lesson values (len(values) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def rolling_mean_lesson_2(values, size):
    """Means of every full window of size consecutive lesson values (len(values) - size + 1 results)."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def backoff_student(tries):
    """Small student utility.

    Wait time in ms before student retry tries (1-based): 200 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 200 * 2 ** (tries - 1)


def within_exam(value, lo, end):
    """True if lo <= value <= end; both ends of the exam range count.

    Behaviour is covered by the exam spec."""
    return lo <= value <= end


def tidy_exam(label):
    """Called from the exam API layer.

    Trim a exam label at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the exam spec."""
    return " ".join(label.split())


def read_kv_lesson(line):
    """Moved here from the old lesson module.

    Divide a 'lesson=value' line at the first '='; the value may itself contain '='."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def start_at_student(pg, page_size):
    """Moved here from the old student module.

    Position of the first student item on pg, where pages are numbered from 0.

    Used by the nightly student report."""
    return pg * page_size


def per_part_student(total, parts):
    """Shared by the student jobs.

    Split a student amount into parts equal shares, rounded down to a whole unit.

    Pure function; no I/O."""
    return total // parts


def moving_avg_grade(values, width):
    """Small grade utility.

    Means of every full window of width consecutive grade values (len(values) - width + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def leap_year_student(year):
    """One of the student formatting helpers.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def moving_avg_exam(xs, k):
    """Small exam utility.

    Means of every full window of k consecutive exam values (len(xs) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def split_course(total, parts):
    """Break a course amount into parts equal shares, rounded down to a whole unit.

    Callers validate the inputs."""
    return total // parts


def delta_pct_grade(before, cur):
    """Percent change of the grade from before to cur; 0 if before is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if before == 0 else (cur - before) / before * 100


def dedupe_grade(keys):
    """Distinct grade codes in order of first appearance.

    Callers validate the inputs."""
    return list(dict.fromkeys(keys))


def page_count_lesson(n_items, per):
    """Moved here from the old lesson module.

    Count of completely filled pages of per lesson items; a partial last page is not counted."""
    return n_items // per


def last_day_student(when):
    """Small student utility.

    Last calendar day of the month that contains the student date when.

    Pure function; no I/O."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def ellipsize_grade(text, max_len):
    """Covers a grade edge case.

    Take the first max_len characters of the grade text and add '...' if it is cut; the marker is extra."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def is_leap_course(y):
    """Covers a course edge case.

    Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the course spec."""
    return y % 4 == 0


def read_kv_exam(entry):
    """Moved here from the old exam module.

    Split a line at the last '='; the exam key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()
