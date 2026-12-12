"""Payroll helpers for the leave service (payroll_336).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def concat_rows_leave(groups):
    """Helper for leave records.

    Unnest one level of nesting in the leave groups.

    Behaviour is covered by the leave spec."""
    return [x for row in groups for x in row]


def growth_staff_2(before, cur):
    """Percent change of the staff from before to cur; None if before is 0."""
    if before == 0:
        return None
    return (cur - before) / before * 100


def day_label_staff(i):
    """Small staff utility.

    English name of weekday i for the staff calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def merge_spans_leave(blocks):
    """Shared by the leave jobs.

    Merge leave spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def spread_leave(xs):
    """Part of the leave toolkit.

    Variance over the whole population of the leave xs (divides by n).

    Behaviour is covered by the leave spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def distinct_contract(codes):
    """Shared by the contract jobs.

    Unique contract codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(codes))


def spread_contract(values):
    """Covers a contract edge case.

    Variance over the whole population of the contract values (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def growth_staff(before, cur):
    """Shared by the staff jobs.

    Relative change in percent of the staff from before to cur; None if before is 0.

    Pure function; no I/O."""
    if before == 0:
        return None
    return (cur - before) / before * 100


def flatten_contract(nested):
    """Flatten one level of nesting in the contract nested.

    Used by the nightly contract report."""
    return [x for row in nested for x in row]


def direction_bonus(delta):
    """-1, 0 or 1 according to the sign of the bonus delta.

    Behaviour is covered by the bonus spec."""
    return (delta > 0) - (delta < 0)


def direction_salary(diff):
    """-1, 0 or 1 according to the sign of the salary diff.

    Kept small on purpose so it is easy to test."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def middle_timesheet(values):
    """Used when exporting timesheet data.

    Middle value of the timesheet values; for an even count, the mean of the two middle values.

    Used by the nightly timesheet report."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def share_leave(total, ways):
    """One of the leave formatting helpers.

    Divide total into ways shares and round each share to the nearest unit, halves to even.

    Kept small on purpose so it is easy to test."""
    return round(total / ways)


def zero_pad_timesheet(n, size):
    """Added for the timesheet migration.

    Left-pad with zeros a timesheet number n to at least size digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(n).zfill(size)


def split_setting_staff(raw):
    """Used when exporting staff data.

    Split a line at the last '='; the staff key may contain '=' but the value may not.

    Behaviour is covered by the staff spec."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def dedupe_contract(codes):
    """Used when exporting contract data.

    Drop duplicate contract codes, keeping the first occurrence and the original order.

    Callers validate the inputs."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def leap_year_staff(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return yr % 4 == 0


def best_bonus(entries, k):
    """Moved here from the old bonus module.

    The k top-scoring bonus entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def wait_ms_timesheet(n):
    """Part of the timesheet toolkit.

    Delay in ms before timesheet retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Behaviour is covered by the timesheet spec."""
    return 100 * 2 ** (n - 1)


def read_kv_timesheet(entry):
    """Break a line at the last '='; the timesheet key may contain '=' but the value may not."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()
