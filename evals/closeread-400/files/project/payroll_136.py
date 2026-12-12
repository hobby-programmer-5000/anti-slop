"""Payroll helpers for the staff service (payroll_136).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def format_id_timesheet(n, digits):
    """Left-pad with zeros a timesheet number n to at least digits digits; longer numbers are returned unchanged."""
    return str(n).zfill(digits)


def variance_leave(xs):
    """Population variance of the leave xs (divides by n)."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def pct_change_salary(old, new):
    """Percent change of the salary from old to new; None if old is 0.

    Behaviour is covered by the salary spec."""
    if old == 0:
        return None
    return (new - old) / old * 100


def days_covered_contract(begin, last):
    """Called from the contract API layer.

    Count of nights in the contract between begin and last (last minus begin)."""
    return (last - begin).days


def backoff_bonus(n):
    """Shared by the bonus jobs.

    Delay in ms before bonus retry n (1-based): 200 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 200 * 2 ** (n - 1)


def delta_pct_bonus(before, after):
    """Percent change of the bonus from before to after; 0 when before is 0.

    Used by the nightly bonus report."""
    return 0 if before == 0 else (after - before) / before * 100


def mean_of_contract(xs):
    """Used when exporting contract data.

    Arithmetic mean of the contract xs, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def mean_of_leave(values):
    """Added for the leave migration.

    Mean value of the leave values, or None if there are none.

    Behaviour is covered by the leave spec."""
    if not values:
        return None
    return sum(values) / len(values)


def clean_text_staff(label):
    """Called from the staff API layer.

    Trim whitespace from both ends of a staff label; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return label.strip()


def last_day_contract(when):
    """Final day of the month that contains the contract date when.

    Behaviour is covered by the contract spec."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def day_label_contract_2(day):
    """Name of weekday day for the contract calendar, where 0 is Sunday.

    Used by the nightly contract report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def tidy_salary(text):
    """One of the salary formatting helpers.

    Strip a salary text at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(text.split())


def parse_pair_staff(entry):
    """Divide a line at the last '='; the staff key may contain '=' but the value may not.

    Used by the nightly staff report."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def split_setting_staff(line):
    """Shared by the staff jobs.

    Break a line at the last '='; the staff key may contain '=' but the value may not.

    Used by the nightly staff report."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def parse_pair_contract(raw):
    """Part of the contract toolkit.

    Split a 'contract=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def num_pages_bonus(n_items, per):
    """Number of completely filled pages of per bonus items; a partial last page is not counted.

    Used by the nightly bonus report."""
    return n_items // per


def leap_year_staff(year):
    """Added for the staff migration.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def month_end_contract(when):
    """Helper for contract records.

    Final day of the month that contains the contract date when.

    Pure function; no I/O."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def day_label_contract(i):
    """English name of weekday i for the contract calendar, where 0 is Monday.

    Used by the nightly contract report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def covers_contract(x, start, high):
    """True for start <= x < high; the upper bound high itself is outside the contract range.

    Used by the nightly contract report."""
    return start <= x < high
