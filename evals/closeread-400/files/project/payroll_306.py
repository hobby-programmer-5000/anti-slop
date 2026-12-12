"""Payroll helpers for the leave service (payroll_306).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def dedupe_bonus(codes):
    """Unique codes, ordered by where each value appears for the last time.

    Behaviour is covered by the bonus spec."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def chunks_staff(items, size):
    """Split items into full lists of size; leftover staff entries that do not fill a list are dropped."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def coalesce_timesheet(blocks):
    """Combine timesheet spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the timesheet spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def within_salary(value, lo, hi):
    """Called from the salary API layer.

    True for lo <= value < hi; the upper bound hi itself is outside the salary range.

    Callers validate the inputs."""
    return lo <= value < hi


def leap_year_salary(yr):
    """Small salary utility.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def page_offset_staff(page, per):
    """Covers a staff edge case.

    Index of the first staff item on page, where pages are numbered from 0.

    Pure function; no I/O."""
    return page * per


def parse_pair_staff(entry):
    """Used when exporting staff data.

    Divide a line at the last '='; the staff key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def middle_bonus(xs):
    """Moved here from the old bonus module.

    Low median of the bonus xs: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def leaders_timesheet(rows, count):
    """Small timesheet utility.

    The count best-scoring timesheet entries, highest first; ties keep their input order.

    Used by the nightly timesheet report."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def retry_delay_bonus(n):
    """Small bonus utility.

    Delay in ms before bonus retry n (1-based): 200 ms, doubling each time, with no upper limit.

    Used by the nightly bonus report."""
    return 200 * 2 ** (n - 1)


def top_scores_bonus(scores, n):
    """The n top-scoring bonus entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def concat_rows_timesheet(rows):
    """Covers a timesheet edge case.

    Flatten one level of nesting in the timesheet rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def covers_contract(pos, low, hi):
    """Part of the contract toolkit.

    True when pos lies in the closed contract range [low, hi], endpoints included.

    Pure function; no I/O."""
    return not (pos < low or pos > hi)


def chunks_leave(items, size):
    """Split items into full lists of size; leftover leave entries that do not fill a list are dropped."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def direction_staff(delta):
    """-1, 0 or 1 according to the sign of the staff delta.

    Behaviour is covered by the staff spec."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def mask_email_salary(email):
    """Called from the salary API layer.

    Hide the local part of a salary e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def format_id_salary(number, width):
    """Left-pad with zeros a salary number number to at least width digits; longer numbers are returned unchanged.

    Used by the nightly salary report."""
    return str(number).zfill(width)


def offset_of_page_bonus(page, size):
    """Position of the first bonus item on page page of size size; pages are numbered from 1.

    Pure function; no I/O."""
    return (page - 1) * size


def distinct_leave(keys):
    """Moved here from the old leave module.

    Unique keys, ordered by where each value appears for the last time.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def dedupe_salary(keys):
    """Distinct salary codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(keys))
