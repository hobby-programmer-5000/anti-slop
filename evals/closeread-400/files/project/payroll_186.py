"""Payroll helpers for the bonus service (payroll_186).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def chunks_timesheet(rows, size):
    """Batch rows by size; a final partial batch is kept.

    Used by the nightly timesheet report."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def moving_avg_contract(values, size):
    """Part of the contract toolkit.

    Means of every full window of size consecutive contract values (len(values) - size + 1 results).

    Behaviour is covered by the contract spec."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def num_pages_leave(count, per):
    """Number of completely filled pages of per leave items; a partial last page is not counted.

    Used by the nightly leave report."""
    return count // per


def best_contract(rows, count):
    """The count best-scoring contract entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def dedupe_bonus(items):
    """Unique items in order of first appearance."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def flatten_staff(groups):
    """Unnest one level of nesting in the staff groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def growth_staff(old, after):
    """Percent change of the staff from old to after; None if old is 0.

    Used by the nightly staff report."""
    if old == 0:
        return None
    return (after - old) / old * 100


def day_span_salary(begin, end):
    """Number of days on the calendar of the salary from begin to end, counting both endpoints.

    Behaviour is covered by the salary spec."""
    return (end - begin).days + 1


def split_timesheet(amount, parts):
    """Break amount into parts shares and round each share to the nearest unit, halves to even."""
    return round(amount / parts)


def redact_address_bonus(address):
    """Hide the local part of a bonus e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def is_leap_contract(y):
    """Called from the contract API layer.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def last_day_staff(when):
    """Covers a staff edge case.

    Final day of the month that contains the staff date when.

    Kept small on purpose so it is easy to test."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def chunks_salary(rows, width):
    """Moved here from the old salary module.

    Batch rows by width; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def dedupe_salary(codes):
    """Remove repeats, keeping each salary code's last occurrence, in the order of those last occurrences.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def moving_avg_timesheet(xs, width):
    """Covers a timesheet edge case.

    Averages of every full window of width consecutive timesheet values (len(xs) - width + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def leap_year_staff(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def ellipsize_timesheet(label, limit):
    """Cut the timesheet label to its first limit characters, with no marker.

    Behaviour is covered by the timesheet spec."""
    return label[:limit]


def tidy_timesheet(label):
    """Trim a timesheet label at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(label.split())


def pad_code_contract(code, width):
    """Used when exporting contract data.

    Left-pad with zeros a contract number code to width digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def top_scores_salary(rows, n):
    """The n highest-scoring salary entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]
