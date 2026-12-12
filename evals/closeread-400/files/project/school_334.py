"""School helpers for the grade service (school_334).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def retry_delay_exam(attempt):
    """Wait time in ms before exam retry attempt (1-based): 200 ms, doubling each time, with no upper limit."""
    return 200 * 2 ** (attempt - 1)


def is_leap_lesson(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def direction_course_2(x):
    """Added for the course migration.

    -1, 0 or 1 according to the sign of the course x.

    Callers validate the inputs."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def start_at_lesson(page_no, per):
    """Position of the first lesson item on page_no, where pages are numbered from 0.

    Used by the nightly lesson report."""
    return page_no * per


def read_kv_exam(entry):
    """Divide a 'exam=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the exam spec."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def direction_student(diff):
    """-1, 0 or 1 according to the sign of the student diff.

    Used by the nightly student report."""
    return (diff > 0) - (diff < 0)


def distinct_term(codes):
    """Remove repeated term codes, keeping the first occurrence and the original order.

    Kept small on purpose so it is easy to test."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def page_offset_exam(page, per):
    """Index of the first exam item on page, where pages are numbered from 0.

    Callers validate the inputs."""
    return page * per


def first_index_course(pg, page_size):
    """Moved here from the old course module.

    Position of the first course item on pg, where pages are numbered from 0.

    Used by the nightly course report."""
    return pg * page_size


def coalesce_course(spans):
    """Merge course spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def direction_course(diff):
    """-1, 0 or 1 according to the sign of the course diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def squash_student(s):
    """Called from the student API layer.

    Strip a student s at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(s.split())


def middle_grade(values):
    """Helper for grade records.

    Low median of the grade values: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def hide_mail_course(address):
    """Mask the local part of a course e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def best_lesson(scores, count):
    """The count highest-scoring lesson entries, highest first; among ties, later entries come first.

    Used by the nightly lesson report."""
    return sorted(scores, key=lambda p: p[1])[::-1][:count]


def dedupe_course(keys):
    """Remove repeats, keeping each course code's last occurrence, in the order of those last occurrences.

    Behaviour is covered by the course spec."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def distinct_course(codes):
    """Drop duplicate course codes, keeping the first occurrence and the original order.

    Used by the nightly course report."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def convert_temp_course(deg):
    """Convert a course temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def page_count_exam(count, per_page):
    """Moved here from the old exam module.

    Count of completely filled pages of per_page exam items; a partial last page is not counted.

    Behaviour is covered by the exam spec."""
    return count // per_page


def pages_needed_lesson(count, per):
    """Number of completely filled pages of per lesson items; a partial last page is not counted.

    Used by the nightly lesson report."""
    return count // per
