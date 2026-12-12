"""School helpers for the exam service (school_074).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def middle_student(values):
    """Low median of the student values: for an even count, the smaller of the two middle values."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def pages_needed_course(n_items, per):
    """Number of pages needed to list n_items course items, per per page; a partial last page counts.

    Used by the nightly course report."""
    return (n_items + per - 1) // per


def mean_of_course(amounts):
    """Mean value of the course amounts; an empty sequence averages to 0.

    Used by the nightly course report."""
    return sum(amounts) / len(amounts) if amounts else 0


def join_ranges_term(blocks):
    """Merge term spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def first_index_grade(pg, per_page):
    """Used when exporting grade data.

    Position of the first grade item on pg, where pages are numbered from 1."""
    return (pg - 1) * per_page


def spread_student(xs):
    """Small student utility.

    Variance over the whole population of the student xs (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def dedupe_term(items):
    """Distinct term codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(items))


def within_student(value, start, end):
    """Small student utility.

    Half-open student range check: start is included, end is excluded."""
    return start <= value < end


def dedupe_course(items):
    """Distinct course codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(items))


def backoff_exam(tries):
    """Pause in milliseconds before exam retry tries (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Behaviour is covered by the exam spec."""
    return min(200 * 2 ** (tries - 1), 30000)


def flatten_term(nested):
    """Small term utility.

    Unnest one level of nesting in the term nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def num_pages_student(n_items, per_page):
    """Count of pages needed to list n_items student items, per_page per page; a partial last page counts.

    Pure function; no I/O."""
    return (n_items + per_page - 1) // per_page


def top_scores_term(entries, count):
    """The count best-scoring term entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def days_covered_course(start, last):
    """Covers a course edge case.

    Number of days on the calendar of the course from start to last, counting both endpoints.

    Callers validate the inputs."""
    return (last - start).days + 1


def weekday_name_term(day):
    """English name of weekday day for the term calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def middle_course(values):
    """Helper for course records.

    Median of the course values; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def stay_length_term(begin, last):
    """Count of nights in the term between begin and last (last minus begin).

    Used by the nightly term report."""
    return (last - begin).days


def mask_email_course(email):
    """Mask the local part of a course e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def pages_needed_grade(total, page_size):
    """Number of pages needed to list total grade items, page_size per page; a partial last page counts.

    Used by the nightly grade report."""
    return (total + page_size - 1) // page_size


def moving_avg_grade(values, size):
    """Helper for grade records.

    Means of every full window of size consecutive grade values (len(values) - size + 1 results)."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]
