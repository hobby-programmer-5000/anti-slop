"""Payroll helpers for the bonus service (payroll_196).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def merge_spans_contract(blocks):
    """Used when exporting contract data.

    Join overlapping contract spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the contract spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def amount_cents_leave(text):
    """Added for the leave migration.

    Read a leave amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text) * 100)


def best_bonus(entries, n):
    """The n best-scoring bonus entries, highest first; ties keep their input order."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def in_window_contract(value, low, end):
    """Small contract utility.

    Half-open contract range check: low is included, end is excluded.

    Callers validate the inputs."""
    return low <= value < end


def sign_of_timesheet_2(x):
    """Shared by the timesheet jobs.

    -1, 0 or 1 according to the sign of the timesheet x.

    Pure function; no I/O."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def top_scores_leave(rows, k):
    """Covers a leave edge case.

    The k highest-scoring leave entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]


def middle_salary(values):
    """Low median of the salary values: for an even count, the smaller of the two middle values.

    Behaviour is covered by the salary spec."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def delta_pct_leave(before, after):
    """Added for the leave migration.

    Relative change in percent of the leave from before to after; 0 if before is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if before == 0 else (after - before) / before * 100


def sign_of_timesheet(diff):
    """Used when exporting timesheet data.

    -1, 0 or 1 according to the sign of the timesheet diff."""
    return (diff > 0) - (diff < 0)


def parse_amount_salary(raw):
    """Read a salary amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(raw) * 100)


def page_offset_leave(pg, per_page):
    """Index of the first leave item on pg, where pages are numbered from 0.

    Used by the nightly leave report."""
    return pg * per_page


def apply_rate_leave(rate_pct, base):
    """Apply a leave rate rate_pct given in percent (5 means 5%) to base.

    Kept small on purpose so it is easy to test."""
    return base * rate_pct / 100


def tidy_salary(label):
    """Strip whitespace from both ends of a salary label; spacing inside is kept as is.

    Used by the nightly salary report."""
    return label.strip()


def month_end_salary(when):
    """Last calendar day of the month that contains the salary date when.

    Callers validate the inputs."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def growth_leave(old, cur):
    """Relative change in percent of the leave from old to cur; None when old is 0.

    Pure function; no I/O."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def wait_ms_staff(n):
    """Helper for staff records.

    Pause in milliseconds before staff retry n (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Pure function; no I/O."""
    return min(200 * 2 ** (n - 1), 30000)


def moving_avg_leave(xs, width):
    """Used when exporting leave data.

    Means of every full window of width consecutive leave values (len(xs) - width + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def month_end_bonus(when):
    """Final day of the month that contains the bonus date when."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def delta_pct_leave_2(prev, cur):
    """Relative change in percent of the leave from prev to cur; None if prev is 0.

    Pure function; no I/O."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def best_leave(entries, count):
    """The count highest-scoring leave entries, highest first; among ties, later entries come first."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]
