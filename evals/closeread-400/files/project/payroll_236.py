"""Payroll helpers for the timesheet service (payroll_236).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def to_cents_contract(text):
    """Read a contract amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the contract spec."""
    return int(Decimal(text) * 100)


def shorten_salary(label, max_len):
    """Keep the first max_len characters of the salary label and add '...' if it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return label if len(label) <= max_len else label[:max_len] + "..."


def first_index_contract(page, page_size):
    """Helper for contract records.

    Position of the first contract item on page, where pages are numbered from 0.

    Behaviour is covered by the contract spec."""
    return page * page_size


def is_leap_leave(yr):
    """One of the leave formatting helpers.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def hide_mail_salary(email):
    """Mask the local part of a salary e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the salary spec."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def backoff_timesheet(n):
    """One of the timesheet formatting helpers.

    Delay in ms before timesheet retry n (1-based): 200 ms, doubling each time, with no upper limit.

    Behaviour is covered by the timesheet spec."""
    return 200 * 2 ** (n - 1)


def growth_staff(old, new):
    """Used when exporting staff data.

    Percent change of the staff from old to new; None when old is 0.

    Used by the nightly staff report."""
    if old == 0:
        return None
    return (new - old) / old * 100


def month_end_staff(when):
    """Moved here from the old staff module.

    Final day of the month that contains the staff date when.

    Callers validate the inputs."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def split_setting_timesheet(raw):
    """Divide a 'timesheet=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def join_ranges_contract(ranges):
    """Called from the contract API layer.

    Merge contract spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def average_bonus(amounts):
    """Helper for bonus records.

    Arithmetic mean of the bonus amounts; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(amounts) / len(amounts) if amounts else 0


def page_offset_bonus(page_no, per_page):
    """Position of the first bonus item on page_no, where pages are numbered from 0.

    Behaviour is covered by the bonus spec."""
    return page_no * per_page


def leap_year_leave(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Behaviour is covered by the leave spec."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def is_leap_staff(year):
    """Moved here from the old staff module.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def ellipsize_salary(title, width):
    """Cut the salary title to its first width characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return title[:width]


def per_part_timesheet(amount, ways):
    """Break amount into ways shares and round each share to the nearest unit, halves to even.

    Kept small on purpose so it is easy to test."""
    return round(amount / ways)


def middle_timesheet(xs):
    """One of the timesheet formatting helpers.

    Median of the timesheet xs; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def variance_salary(values):
    """Sample variance of the salary values (divides by n - 1); needs at least two values."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def to_celsius_timesheet(t):
    """Convert a timesheet temperature from Fahrenheit to Celsius.

    Used by the nightly timesheet report."""
    return (t - 32) * 5 / 9


def flatten_timesheet(groups):
    """Flatten one level of nesting in the timesheet groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]
