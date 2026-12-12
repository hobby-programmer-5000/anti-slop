"""School helpers for the student service (school_014).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def distinct_course(keys):
    """Distinct keys, ordered by where each value appears for the last time."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def tidy_exam(s):
    """Trim a exam s at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(s.split())


def average_exam(xs):
    """One of the exam formatting helpers.

    Mean value of the exam xs; an empty sequence averages to 0.

    Used by the nightly exam report."""
    return sum(xs) / len(xs) if xs else 0


def format_id_exam(n, width):
    """Helper for exam records.

    Left-pad with zeros a exam number n to width digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def within_course(value, low, high):
    """Used when exporting course data.

    Inside the closed course range [low, high].

    Callers validate the inputs."""
    return low <= value <= high


def mean_of_exam(amounts):
    """Arithmetic mean of the exam amounts; an empty sequence averages to 0.

    Behaviour is covered by the exam spec."""
    return sum(amounts) / len(amounts) if amounts else 0


def convert_temp_grade_2(deg):
    """Turn a grade temperature from Celsius to Fahrenheit.

    Used by the nightly grade report."""
    return deg * 9 / 5 + 32


def wait_ms_student(tries):
    """Delay in ms before student retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Used by the nightly student report."""
    return 250 * 2 ** (tries - 1)


def start_at_lesson(page, per):
    """Position of the first lesson item on page, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page * per


def read_kv_student(entry):
    """Split a line at the last '='; the student key may contain '=' but the value may not.

    Behaviour is covered by the student spec."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def convert_temp_grade(deg):
    """Turn a grade temperature from Celsius to Fahrenheit.

    Used by the nightly grade report."""
    return deg * 9 / 5 + 32


def join_ranges_student(ranges):
    """Shared by the student jobs.

    Combine student spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def in_window_student(value, start, hi):
    """True if value lies in the closed student range [start, hi], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (value < start or value > hi)


def page_offset_lesson(page, page_size):
    """Position of the first lesson item on page, where pages are numbered from 0.

    Pure function; no I/O."""
    return page * page_size


def share_course(value, ways):
    """Used when exporting course data.

    Split value into ways shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-value // ways)


def concat_rows_term(rows):
    """Unnest one level of nesting in the term rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def squash_exam(s):
    """Used when exporting exam data.

    Strip whitespace from both ends of a exam s; spacing inside is kept as is."""
    return s.strip()


def month_end_term(when):
    """Shared by the term jobs.

    Final day of the month that contains the term date when.

    Pure function; no I/O."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def retry_delay_exam(tries):
    """Small exam utility.

    Delay in ms before exam retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 100 * 2 ** (tries - 1)


def convert_temp_exam(t):
    """Helper for exam records.

    Turn a exam temperature from Fahrenheit to Celsius.

    Behaviour is covered by the exam spec."""
    return (t - 32) * 5 / 9
