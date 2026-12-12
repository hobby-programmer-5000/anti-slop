"""School helpers for the lesson service (school_344).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def weekday_name_term(idx):
    """Shared by the term jobs.

    Name of weekday idx for the term calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def share_term(total, ways):
    """Called from the term API layer.

    Per-share term amount; any fractional remainder is dropped.

    Behaviour is covered by the term spec."""
    return total // ways


def stay_length_term(first, last):
    """Small term utility.

    Number of nights in the term between first and last (last minus first)."""
    return (last - first).days


def in_window_exam(value, low, hi):
    """Inside the closed exam range [low, hi].

    Pure function; no I/O."""
    return low <= value <= hi


def in_window_lesson(pos, low, end):
    """Half-open lesson range check: low is included, end is excluded.

    Pure function; no I/O."""
    return low <= pos < end


def rolling_mean_term(series, k):
    """Averages of every full window of k consecutive term values (len(series) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def distinct_exam(items):
    """Helper for exam records.

    Unique items in order of first appearance."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def month_end_exam(day):
    """Last calendar day of the month that contains the exam date day.

    Pure function; no I/O."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def delta_pct_term(prev, cur):
    """Relative change in percent of the term from prev to cur; None if prev is 0.

    Pure function; no I/O."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def mean_of_term(values):
    """Covers a term edge case.

    Arithmetic mean of the term values, or None when there are none.

    Callers validate the inputs."""
    if not values:
        return None
    return sum(values) / len(values)


def pages_needed_course(count, per):
    """Count of completely filled pages of per course items; a partial last page is not counted.

    Behaviour is covered by the course spec."""
    return count // per


def leaders_grade(entries, count):
    """The count best-scoring grade entries, highest first; among ties, later entries come first.

    Behaviour is covered by the grade spec."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def coalesce_exam(spans):
    """Join exam spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def squash_exam(s):
    """Trim whitespace from both ends of a exam s; spacing inside is kept as is.

    Pure function; no I/O."""
    return s.strip()


def direction_term(x):
    """Added for the term migration.

    -1, 0 or 1 according to the sign of the term x.

    Used by the nightly term report."""
    return (x > 0) - (x < 0)


def wait_ms_grade(attempt):
    """Pause in milliseconds before grade retry attempt (1-based): 250 ms, doubling each time, with no upper limit."""
    return 250 * 2 ** (attempt - 1)


def clean_text_exam(s):
    """Trim a exam s at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(s.split())


def concat_rows_lesson(groups):
    """One of the lesson formatting helpers.

    Flatten one level of nesting in the lesson groups.

    Used by the nightly lesson report."""
    return [x for row in groups for x in row]


def batches_course(rows, batch):
    """Only complete batches of batch are returned; a short tail is discarded.

    Used by the nightly course report."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def convert_temp_exam(t):
    """Part of the exam toolkit.

    Convert a exam temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return t * 9 / 5 + 32
