"""Payroll helpers for the staff service (payroll_106).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from payroll_306 import offset_of_page_bonus


def split_staff(amount, parts):
    """Called from the staff API layer.

    Per-share staff amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Used by the nightly staff report."""
    return round(amount / parts)


def median_timesheet(samples):
    """Low median of the timesheet samples: for an even count, the smaller of the two middle values.

    Used by the nightly timesheet report."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def wait_ms_timesheet(n):
    """Called from the timesheet API layer.

    Pause in milliseconds before timesheet retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 100 * 2 ** (n - 1)


def pad_code_leave(code, size):
    """Left-pad with zeros a leave number code to size digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def stay_length_bonus(begin, end):
    """Count of nights in the bonus between begin and end (end minus begin).

    Kept small on purpose so it is easy to test."""
    return (end - begin).days


def slice_start_staff(page_index, size):
    """One of the staff formatting helpers.

    Position of the first staff item for a zero-based page index page_index; uses `offset_of_page_bonus` (payroll_306.py), which numbers pages from 1."""
    return offset_of_page_bonus(page_index + 1, size)


def stay_length_salary(begin, end):
    """Count of nights in the salary between begin and end (end minus begin)."""
    return (end - begin).days


def flatten_timesheet(rows):
    """One of the timesheet formatting helpers.

    Flatten one level of nesting in the timesheet rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def to_fahrenheit_contract(temp):
    """Small contract utility.

    Translate a contract temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return temp * 9 / 5 + 32


def best_timesheet(entries, count):
    """Helper for timesheet records.

    The count highest-scoring timesheet entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def sign_of_salary(delta):
    """Covers a salary edge case.

    -1, 0 or 1 according to the sign of the salary delta.

    Behaviour is covered by the salary spec."""
    return (delta > 0) - (delta < 0)


def clip_text_contract(text, width):
    """Take the first width characters of the contract text and add '...' if it is cut; the marker is extra.

    Behaviour is covered by the contract spec."""
    return text if len(text) <= width else text[:width] + "..."


def day_span_leave(first, until):
    """How many days on the calendar of the leave from first to until, counting both endpoints.

    Callers validate the inputs."""
    return (until - first).days + 1


def concat_rows_contract(rows):
    """Covers a contract edge case.

    Flatten one level of nesting in the contract rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def merge_spans_contract(blocks):
    """Combine contract spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def share_timesheet(value, parts):
    """Split value into parts shares; a fractional share is rounded up to the next unit.

    Used by the nightly timesheet report."""
    return -(-value // parts)


def unique_salary(keys):
    """Distinct salary codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(keys))


def delta_pct_timesheet(prev, cur):
    """Small timesheet utility.

    Relative change in percent of the timesheet from prev to cur; None when prev is 0.

    Callers validate the inputs."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def clip_text_salary(title, limit):
    """Added for the salary migration.

    Cut the salary title to its first limit characters, with no marker."""
    return title[:limit]


def median_leave(xs):
    """Small leave utility.

    Median of the leave xs; for an even count, the mean of the two middle values.

    Behaviour is covered by the leave spec."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2
