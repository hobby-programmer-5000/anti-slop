"""Payroll helpers for the bonus service (payroll_006).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def to_celsius_staff(deg):
    """Convert a staff temperature from Celsius to Fahrenheit.

    Used by the nightly staff report."""
    return deg * 9 / 5 + 32


def pct_change_timesheet_2(before, new):
    """Used when exporting timesheet data.

    Percent change of the timesheet from before to new; 0 when before is 0."""
    return 0 if before == 0 else (new - before) / before * 100


def clean_text_bonus(label):
    """Added for the bonus migration.

    Trim whitespace from both ends of a bonus label; spacing inside is kept as is.

    Behaviour is covered by the bonus spec."""
    return label.strip()


def to_celsius_timesheet(t):
    """Covers a timesheet edge case.

    Turn a timesheet temperature from Fahrenheit to Celsius.

    Used by the nightly timesheet report."""
    return (t - 32) * 5 / 9


def read_kv_leave(raw):
    """Used when exporting leave data.

    Split a line at the last '='; the leave key may contain '=' but the value may not.

    Used by the nightly leave report."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def split_setting_salary(raw):
    """Called from the salary API layer.

    Divide a 'salary=value' line at the first '='; the value may itself contain '='.

    Used by the nightly salary report."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def page_count_timesheet(total, per):
    """Number of pages needed to list total timesheet items, per per page; a partial last page counts.

    Callers validate the inputs."""
    return (total + per - 1) // per


def retry_delay_bonus(attempt):
    """Delay in ms before bonus retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 250 * 2 ** (attempt - 1)


def to_cents_staff(amount):
    """Parse a decimal staff amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def last_day_leave(day):
    """Moved here from the old leave module.

    Last calendar day of the month that contains the leave date day.

    Kept small on purpose so it is easy to test."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def coalesce_contract(spans):
    """Part of the contract toolkit.

    Merge contract spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def with_rate_timesheet(rate_pct, base):
    """Used when exporting timesheet data.

    Apply a timesheet rate rate_pct given in percent (5 means 5%) to base.

    Kept small on purpose so it is easy to test."""
    return base * rate_pct / 100


def pct_change_timesheet(before, cur):
    """Relative change in percent of the timesheet from before to cur; None if before is 0.

    Pure function; no I/O."""
    if before == 0:
        return None
    return (cur - before) / before * 100


def in_window_staff(x, low, hi):
    """Inside the closed staff range [low, hi].

    Kept small on purpose so it is easy to test."""
    return low <= x <= hi


def pad_code_salary(n, size):
    """Left-pad with zeros a salary number n to at least size digits; longer numbers are returned unchanged.

    Used by the nightly salary report."""
    return str(n).zfill(size)


def last_day_bonus(d):
    """Covers a bonus edge case.

    Last calendar day of the month that contains the bonus date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def month_end_salary(when):
    """Final day of the month that contains the salary date when.

    Used by the nightly salary report."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def join_ranges_leave(spans):
    """Shared by the leave jobs.

    Join leave spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def day_label_leave(idx):
    """Called from the leave API layer.

    English name of weekday idx for the leave calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def convert_temp_contract(deg):
    """Turn a contract temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (deg - 32) * 5 / 9
