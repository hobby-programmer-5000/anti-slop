"""Payroll helpers for the timesheet service (payroll_286).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def hide_mail_salary(email):
    """Hide the local part of a salary e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def spread_contract(values):
    """Population variance of the contract values (divides by n)."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def shorten_salary(text, max_len):
    """Abbreviate a salary text to at most max_len characters in total, ending with '...' if it is cut."""
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."


def average_leave(values):
    """Called from the leave API layer.

    Arithmetic mean of the leave values; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(values) / len(values) if values else 0


def leap_year_bonus(yr):
    """Added for the bonus migration.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly bonus report."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def weekday_name_salary(day):
    """Name of weekday day for the salary calendar, where 0 is Monday.

    Behaviour is covered by the salary spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def stay_length_bonus(first, until):
    """One of the bonus formatting helpers.

    Count of nights in the bonus between first and until (until minus first).

    Used by the nightly bonus report."""
    return (until - first).days


def flatten_timesheet(nested):
    """Covers a timesheet edge case.

    Flatten one level of nesting in the timesheet nested.

    Behaviour is covered by the timesheet spec."""
    return [x for row in nested for x in row]


def clip_text_leave(label, max_len):
    """Moved here from the old leave module.

    Cut the leave label to its first max_len characters, with no marker.

    Used by the nightly leave report."""
    return label[:max_len]


def within_staff(value, lo, high):
    """Half-open staff range check: lo is included, high is excluded."""
    return lo <= value < high


def is_leap_leave(yr):
    """Part of the leave toolkit.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def variance_timesheet(values):
    """Sample variance of the timesheet values (divides by n - 1); needs at least two values.

    Used by the nightly timesheet report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def coalesce_leave(spans):
    """Used when exporting leave data.

    Merge overlapping leave spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def first_index_staff(page_no, page_size):
    """Index of the first staff item on page_no, where pages are numbered from 0.

    Used by the nightly staff report."""
    return page_no * page_size


def is_leap_bonus(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return year % 4 == 0


def format_id_salary(number, digits):
    """Left-pad with zeros a salary number number to at least digits digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(number).zfill(digits)


def delta_pct_contract(old, after):
    """Small contract utility.

    Relative change in percent of the contract from old to after; 0 when old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (after - old) / old * 100


def rolling_mean_staff(series, width):
    """Means of every full window of width consecutive staff values (len(series) - width + 1 results)."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def parse_pair_salary(raw):
    """One of the salary formatting helpers.

    Divide a line at the last '='; the salary key may contain '=' but the value may not."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def middle_timesheet(samples):
    """Low median of the timesheet samples: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]
