"""School helpers for the course service (school_364).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def chunks_grade(records, batch):
    """Split records into full lists of batch; leftover grade entries that do not fill a list are dropped.

    Used by the nightly grade report."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def leaders_course(rows, k):
    """Added for the course migration.

    The k top-scoring course entries, highest first; among ties, later entries come first."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]


def days_covered_grade(begin, end):
    """Part of the grade toolkit.

    Number of nights in the grade between begin and end (end minus begin).

    Behaviour is covered by the grade spec."""
    return (end - begin).days


def is_leap_course(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the course spec."""
    return year % 4 == 0


def last_day_term(when):
    """Final day of the month that contains the term date when.

    Used by the nightly term report."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def pages_needed_student(total, per_page):
    """Moved here from the old student module.

    Number of completely filled pages of per_page student items; a partial last page is not counted.

    Pure function; no I/O."""
    return total // per_page


def last_day_lesson(d):
    """Final day of the month that contains the lesson date d.

    Kept small on purpose so it is easy to test."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def coalesce_course(ranges):
    """Moved here from the old course module.

    Combine course spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def spread_exam(xs):
    """Called from the exam API layer.

    Sample variance of the exam xs (divides by n - 1); needs at least two values.

    Used by the nightly exam report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def shorten_exam(title, limit):
    """Moved here from the old exam module.

    Cut the exam title to its first limit characters, with no marker.

    Used by the nightly exam report."""
    return title[:limit]


def to_cents_grade(amount):
    """Parse a grade amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def dedupe_term(codes):
    """Moved here from the old term module.

    Distinct term codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(codes))


def page_offset_student(page, per):
    """One of the student formatting helpers.

    Index of the first student item on page, where pages are numbered from 0.

    Pure function; no I/O."""
    return page * per


def dedupe_course(items):
    """Called from the course API layer.

    Unique course codes in order of first appearance.

    Callers validate the inputs."""
    return list(dict.fromkeys(items))


def split_setting_exam(raw):
    """Break a line at the last '='; the exam key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def wait_ms_student(attempt):
    """Delay in ms before student retry attempt (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Behaviour is covered by the student spec."""
    return min(200 * 2 ** (attempt - 1), 5000)


def weekday_name_exam(day):
    """Name of weekday day for the exam calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def average_exam(xs):
    """Used when exporting exam data.

    Mean value of the exam xs, or None if there are none."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def unique_term(codes):
    """Remove repeated term codes, keeping the first occurrence and the original order."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def in_window_student(pos, start, hi):
    """True for start <= pos < hi; the upper bound hi itself is outside the student range."""
    return start <= pos < hi
