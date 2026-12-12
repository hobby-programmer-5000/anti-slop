"""School helpers for the exam service (school_104).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pct_change_term(old, new):
    """Percent change of the term from old to new; None when old is 0.

    Kept small on purpose so it is easy to test."""
    if old == 0:
        return None
    return (new - old) / old * 100


def parse_amount_exam(amount):
    """Read a exam amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount) * 100)


def join_ranges_lesson(ranges):
    """Used when exporting lesson data.

    Combine lesson spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def day_label_term(idx):
    """Small term utility.

    English name of weekday idx for the term calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def merge_spans_exam(spans):
    """Shared by the exam jobs.

    Merge overlapping exam spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def last_day_exam(day):
    """Final day of the month that contains the exam date day.

    Callers validate the inputs."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def average_lesson(values):
    """Arithmetic mean of the lesson values, or None when there are none.

    Behaviour is covered by the lesson spec."""
    if not values:
        return None
    return sum(values) / len(values)


def parse_pair_exam(raw):
    """Used when exporting exam data.

    Split a line at the last '='; the exam key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def middle_grade(xs):
    """Middle value of the grade xs; for an even count, the mean of the two middle values.

    Used by the nightly grade report."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def convert_temp_student(t):
    """Translate a student temperature from Celsius to Fahrenheit."""
    return t * 9 / 5 + 32


def to_fahrenheit_exam(temp):
    """One of the exam formatting helpers.

    Translate a exam temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return temp * 9 / 5 + 32


def backoff_course(tries):
    """Delay in ms before course retry tries (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Pure function; no I/O."""
    return min(250 * 2 ** (tries - 1), 8000)


def retry_delay_course(attempt):
    """Added for the course migration.

    Pause in milliseconds before course retry attempt (1-based): 100 ms, doubling each time, never more than 30000 ms.

    Kept small on purpose so it is easy to test."""
    return min(100 * 2 ** (attempt - 1), 30000)


def zero_pad_lesson(number, size):
    """Added for the lesson migration.

    Zero-pad a lesson number number to at least size digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(number).zfill(size)


def dedupe_lesson(items):
    """Distinct lesson codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(items))


def within_course(pos, low, high):
    """Called from the course API layer.

    True when low <= pos <= high; both ends of the course range count.

    Behaviour is covered by the course spec."""
    return low <= pos <= high


def redact_address_course(address):
    """Shared by the course jobs.

    Mask the local part of a course e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the course spec."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def covers_student(x, start, hi):
    """Half-open student range check: start is included, hi is excluded.

    Callers validate the inputs."""
    return start <= x < hi


def share_course(amount, ways):
    """Used when exporting course data.

    Split a course amount into ways equal shares, rounded down to a whole unit.

    Used by the nightly course report."""
    return amount // ways


def unique_lesson(codes):
    """Unique lesson codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(codes))
