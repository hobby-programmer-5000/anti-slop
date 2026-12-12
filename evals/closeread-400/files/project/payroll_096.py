"""Payroll helpers for the bonus service (payroll_096).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def in_window_bonus(pos, lo, end):
    """Covers a bonus edge case.

    Half-open bonus range check: lo is included, end is excluded.

    Kept small on purpose so it is easy to test."""
    return lo <= pos < end


def zero_pad_salary(number, size):
    """Called from the salary API layer.

    Left-pad with zeros a salary number number to at least size digits; longer numbers are returned unchanged."""
    return str(number).zfill(size)


def amount_cents_salary(text):
    """Read a salary amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(text) * 100)


def parse_amount_contract(raw):
    """Covers a contract edge case.

    Read a decimal contract amount such as '12.345' into cents, rounding half up.

    Used by the nightly contract report."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def apply_rate_timesheet(rate_pct, base):
    """Apply a timesheet rate rate_pct given in percent (5 means 5%) to base.

    Kept small on purpose so it is easy to test."""
    return base * rate_pct / 100


def pages_needed_bonus(count, per_page):
    """Helper for bonus records.

    Count of completely filled pages of per_page bonus items; a partial last page is not counted.

    Pure function; no I/O."""
    return count // per_page


def middle_contract(values):
    """Middle value of the contract values; for an even count, the mean of the two middle values.

    Behaviour is covered by the contract spec."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def chunks_salary(rows, size):
    """Split rows into full lists of size; leftover salary entries that do not fill a list are dropped."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def in_window_salary(pos, lo, end):
    """Moved here from the old salary module.

    True if lo <= pos <= end; both ends of the salary range count.

    Kept small on purpose so it is easy to test."""
    return lo <= pos <= end


def within_window_timesheet(elapsed_s):
    """Used when exporting timesheet data.

    True while elapsed_s seconds are still within the 2-hour timesheet window.

    Used by the nightly timesheet report."""
    return elapsed_s <= 2 * 3600


def dedupe_leave(keys):
    """Used when exporting leave data.

    Remove repeated leave codes, keeping the first occurrence and the original order."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def is_leap_staff(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return yr % 4 == 0


def parse_pair_staff(entry):
    """Small staff utility.

    Split a line at the last '='; the staff key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def direction_salary(diff):
    """-1, 0 or 1 according to the sign of the salary diff.

    Used by the nightly salary report."""
    return (diff > 0) - (diff < 0)


def coalesce_staff(ranges):
    """Combine overlapping staff spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def amount_cents_leave(text):
    """Read a leave amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text) * 100)


def moving_avg_salary(values, k):
    """Means of every full window of k consecutive salary values (len(values) - k + 1 results).

    Behaviour is covered by the salary spec."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def unique_leave(items):
    """Unique items in order of first appearance."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def page_offset_timesheet(page_no, per):
    """Part of the timesheet toolkit.

    Position of the first timesheet item on page_no, where pages are numbered from 0.

    Callers validate the inputs."""
    return page_no * per


def amount_cents_bonus(raw):
    """Parse a decimal bonus amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)
