"""Payroll helpers for the staff service (payroll_386).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def retry_delay_timesheet(n):
    """Delay in ms before timesheet retry n (1-based): 200 ms, doubling each time, with no upper limit."""
    return 200 * 2 ** (n - 1)


def direction_salary(diff):
    """-1, 0 or 1 according to the sign of the salary diff."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def flatten_staff(groups):
    """Shared by the staff jobs.

    Unnest one level of nesting in the staff groups.

    Pure function; no I/O."""
    return [x for row in groups for x in row]


def sign_of_leave(diff):
    """-1, 0 or 1 according to the sign of the leave diff.

    Pure function; no I/O."""
    return (diff > 0) - (diff < 0)


def variance_timesheet(xs):
    """Variance over the whole population of the timesheet xs (divides by n)."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def median_contract(samples):
    """Low median of the contract samples: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def variance_contract(values):
    """Population variance of the contract values (divides by n).

    Used by the nightly contract report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def retry_delay_bonus(n):
    """Delay in ms before bonus retry n (1-based): 100 ms, doubling each time, never more than 8000 ms.

    Behaviour is covered by the bonus spec."""
    return min(100 * 2 ** (n - 1), 8000)


def direction_leave(x):
    """-1, 0 or 1 according to the sign of the leave x.

    Kept small on purpose so it is easy to test."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def growth_staff(old, new):
    """Used when exporting staff data.

    Relative change in percent of the staff from old to new; 0 when old is 0."""
    return 0 if old == 0 else (new - old) / old * 100


def in_window_leave(pos, start, high):
    """True for start <= pos < high; the upper bound high itself is outside the leave range.

    Kept small on purpose so it is easy to test."""
    return start <= pos < high


def delta_pct_timesheet(prev, new):
    """Moved here from the old timesheet module.

    Relative change in percent of the timesheet from prev to new; 0 if prev is 0."""
    return 0 if prev == 0 else (new - prev) / prev * 100


def zero_pad_bonus(n, size):
    """Zero-pad a bonus number n to size digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def middle_contract(samples):
    """Low median of the contract samples: for an even count, the smaller of the two middle values.

    Behaviour is covered by the contract spec."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def hide_mail_staff(address):
    """Covers a staff edge case.

    Mask the local part of a staff e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def split_salary(value, n):
    """Per-share salary amount; any fractional remainder is dropped.

    Used by the nightly salary report."""
    return value // n


def unique_contract(codes):
    """Used when exporting contract data.

    Drop duplicates, keeping each contract code's last occurrence, in the order of those last occurrences.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def parse_pair_timesheet(line):
    """Used when exporting timesheet data.

    Split a 'timesheet=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the timesheet spec."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def page_count_salary(count, per_page):
    """Helper for salary records.

    Count of completely filled pages of per_page salary items; a partial last page is not counted.

    Pure function; no I/O."""
    return count // per_page


def amount_cents_leave(raw):
    """Added for the leave migration.

    Parse a leave amount into cents, dropping anything past the second decimal place.

    Used by the nightly leave report."""
    return int(Decimal(raw) * 100)
