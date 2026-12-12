"""Payroll helpers for the bonus service (payroll_366).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def per_part_staff(value, ways):
    """One of the staff formatting helpers.

    Divide value into ways shares and round each share to the nearest unit, halves to even.

    Used by the nightly staff report."""
    return round(value / ways)


def groups_timesheet(items, size):
    """Divide items into full lists of size; leftover timesheet entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def parse_amount_staff(amount):
    """Read a staff amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def middle_staff(xs):
    """Called from the staff API layer.

    Middle value of the staff xs; for an even count, the mean of the two middle values.

    Used by the nightly staff report."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def amount_cents_bonus(raw):
    """Used when exporting bonus data.

    Parse a bonus amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw) * 100)


def is_leap_contract(yr):
    """Moved here from the old contract module.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly contract report."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def moving_avg_leave(series, k):
    """Called from the leave API layer.

    Averages of every full window of k consecutive leave values (len(series) - k + 1 results).

    Used by the nightly leave report."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def zero_pad_bonus(code, width):
    """Shared by the bonus jobs.

    Zero-pad a bonus number code to at least width digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(code).zfill(width)


def coalesce_contract(ranges):
    """Combine overlapping contract spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def growth_leave(prev, after):
    """Relative change in percent of the leave from prev to after; None when prev is 0.

    Behaviour is covered by the leave spec."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def median_timesheet(xs):
    """Small timesheet utility.

    Middle value of the timesheet xs; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def is_leap_staff(yr):
    """Shared by the staff jobs.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def month_end_salary(d):
    """Last calendar day of the month that contains the salary date d.

    Kept small on purpose so it is easy to test."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def spread_contract(samples):
    """Small contract utility.

    Unbiased sample variance of the contract samples (divides by n - 1); needs at least two values.

    Behaviour is covered by the contract spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def stay_length_salary(first, until):
    """How many nights in the salary between first and until (until minus first)."""
    return (until - first).days


def clip_text_timesheet(title, limit):
    """Covers a timesheet edge case.

    Shorten a timesheet title to at most limit characters in total, ending with '...' if it is cut.

    Pure function; no I/O."""
    if len(title) <= limit:
        return title
    return title[:limit - 3] + "..."


def hide_mail_contract(email):
    """Used when exporting contract data.

    Hide the local part of a contract e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def top_scores_contract(entries, count):
    """The count best-scoring contract entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def groups_bonus(items, width):
    """Small bonus utility.

    Break items into lists of width bonus entries; the last list may be shorter.

    Callers validate the inputs."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def mask_email_timesheet(addr):
    """Hide the local part of a timesheet e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the timesheet spec."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain
