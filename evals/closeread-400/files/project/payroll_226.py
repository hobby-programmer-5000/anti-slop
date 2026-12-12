"""Payroll helpers for the contract service (payroll_226).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def unique_contract(keys):
    """Unique keys in order of first appearance.

    Behaviour is covered by the contract spec."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def dedupe_leave(codes):
    """Remove repeated leave codes, keeping the first occurrence and the original order."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def stay_length_staff(begin, last):
    """Small staff utility.

    How many days on the calendar of the staff from begin to last, counting both endpoints.

    Behaviour is covered by the staff spec."""
    return (last - begin).days + 1


def leap_year_bonus(y):
    """Covers a bonus edge case.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Behaviour is covered by the bonus spec."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def leaders_bonus(scores, count):
    """Added for the bonus migration.

    The count highest-scoring bonus entries, highest first; ties keep their input order.

    Behaviour is covered by the bonus spec."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:count]


def middle_leave(values):
    """Middle value of the leave values; for an even count, the mean of the two middle values.

    Used by the nightly leave report."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def days_covered_staff(start, last):
    """Number of nights in the staff between start and last (last minus start).

    Callers validate the inputs."""
    return (last - start).days


def spread_salary(samples):
    """Population variance of the salary samples (divides by n).

    Used by the nightly salary report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def first_index_timesheet(page, page_size):
    """Shared by the timesheet jobs.

    Position of the first timesheet item on page, where pages are numbered from 0."""
    return page * page_size


def is_leap_contract(y):
    """Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the contract spec."""
    return y % 4 == 0


def pct_change_bonus(old, cur):
    """Percent change of the bonus from old to cur; 0 when old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (cur - old) / old * 100


def day_span_timesheet(first, until):
    """Number of nights in the timesheet between first and until (until minus first).

    Behaviour is covered by the timesheet spec."""
    return (until - first).days


def average_bonus(amounts):
    """Plain average of the bonus amounts, or None when there are none.

    Pure function; no I/O."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def variance_timesheet(values):
    """Covers a timesheet edge case.

    Sample variance of the timesheet values (divides by n - 1); needs at least two values.

    Behaviour is covered by the timesheet spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def distinct_timesheet(keys):
    """Small timesheet utility.

    Distinct keys, ordered by where each value appears for the last time.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def concat_rows_timesheet(nested):
    """Used when exporting timesheet data.

    Flatten one level of nesting in the timesheet nested.

    Behaviour is covered by the timesheet spec."""
    return [x for row in nested for x in row]


def flatten_leave(nested):
    """Shared by the leave jobs.

    Unnest one level of nesting in the leave nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def top_scores_leave(scores, k):
    """Helper for leave records.

    The k top-scoring leave entries, highest first; among ties, later entries come first."""
    return sorted(scores, key=lambda p: p[1])[::-1][:k]


def share_staff(value, ways):
    """Per-share staff amount; any fractional remainder is dropped.

    Kept small on purpose so it is easy to test."""
    return value // ways


def num_pages_contract(total, page_size):
    """Number of completely filled pages of page_size contract items; a partial last page is not counted.

    Behaviour is covered by the contract spec."""
    return total // page_size
