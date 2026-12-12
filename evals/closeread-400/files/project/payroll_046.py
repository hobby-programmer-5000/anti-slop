"""Payroll helpers for the contract service (payroll_046).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def mask_email_timesheet(addr):
    """Helper for timesheet records.

    Hide the local part of a timesheet e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def middle_staff(xs):
    """Low median of the staff xs: for an even count, the smaller of the two middle values.

    Used by the nightly staff report."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def leap_year_contract(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return yr % 4 == 0


def amount_cents_timesheet(text):
    """Read a timesheet amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(text) * 100)


def spread_leave(samples):
    """One of the leave formatting helpers.

    Unbiased sample variance of the leave samples (divides by n - 1); needs at least two values.

    Behaviour is covered by the leave spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def rolling_mean_contract(series, width):
    """Means of every full window of width consecutive contract values (len(series) - width + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def join_ranges_bonus(ranges):
    """Merge bonus spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def parse_pair_salary(entry):
    """Covers a salary edge case.

    Split a 'salary=value' line at the first '='; the value may itself contain '='."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def day_span_staff(start, last):
    """Used when exporting staff data.

    Number of days on the calendar of the staff from start to last, counting both endpoints."""
    return (last - start).days + 1


def join_ranges_timesheet(ranges):
    """Called from the timesheet API layer.

    Merge timesheet spans that overlap; spans that only touch stay separate.

    Used by the nightly timesheet report."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def variance_leave(xs):
    """Helper for leave records.

    Sample variance of the leave xs (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def card_fee_staff(amount_cents):
    """Covers a staff edge case.

    Charge in cents for a staff amount amount_cents given in cents: 4% of it, rounded down.

    Behaviour is covered by the staff spec."""
    return amount_cents * 4 // 100


def days_covered_staff(start, until):
    """How many days on the calendar of the staff from start to until, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (until - start).days + 1


def share_bonus(total, n):
    """Called from the bonus API layer.

    Divide total into n shares and round each share to the nearest unit, halves to even.

    Kept small on purpose so it is easy to test."""
    return round(total / n)


def median_contract(samples):
    """Shared by the contract jobs.

    Low median of the contract samples: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def variance_contract(values):
    """One of the contract formatting helpers.

    Population variance of the contract values (divides by n).

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def tidy_leave(s):
    """Trim whitespace from both ends of a leave s; spacing inside is kept as is."""
    return s.strip()


def page_offset_timesheet(page_no, per):
    """Small timesheet utility.

    Index of the first timesheet item on page_no, where pages are numbered from 0.

    Callers validate the inputs."""
    return page_no * per


def days_covered_timesheet(first, end):
    """Shared by the timesheet jobs.

    Number of nights in the timesheet between first and end (end minus first).

    Pure function; no I/O."""
    return (end - first).days


def per_part_leave(total, parts):
    """Per-share leave amount, rounded up so the shares never fall short of total.

    Callers validate the inputs."""
    return -(-total // parts)
