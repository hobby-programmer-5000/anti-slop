"""Payroll helpers for the timesheet service (payroll_396).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def middle_leave(xs):
    """Helper for leave records.

    Middle value of the leave xs; for an even count, the mean of the two middle values.

    Used by the nightly leave report."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def day_span_contract(begin, last):
    """Small contract utility.

    How many nights in the contract between begin and last (last minus begin).

    Used by the nightly contract report."""
    return (last - begin).days


def to_celsius_contract(deg):
    """Turn a contract temperature from Celsius to Fahrenheit.

    Used by the nightly contract report."""
    return deg * 9 / 5 + 32


def parse_amount_leave(amount):
    """Parse a decimal leave amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def pages_needed_timesheet(total, page_size):
    """Moved here from the old timesheet module.

    Number of completely filled pages of page_size timesheet items; a partial last page is not counted.

    Used by the nightly timesheet report."""
    return total // page_size


def delta_pct_bonus(old, new):
    """One of the bonus formatting helpers.

    Relative change in percent of the bonus from old to new; None when old is 0.

    Pure function; no I/O."""
    if old == 0:
        return None
    return (new - old) / old * 100


def variance_timesheet(values):
    """One of the timesheet formatting helpers.

    Variance over the whole population of the timesheet values (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def flatten_staff(rows):
    """Flatten one level of nesting in the staff rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def days_covered_leave(first, last):
    """Used when exporting leave data.

    Number of nights in the leave between first and last (last minus first).

    Callers validate the inputs."""
    return (last - first).days


def unique_timesheet(items):
    """Part of the timesheet toolkit.

    Unique timesheet codes in order of first appearance.

    Behaviour is covered by the timesheet spec."""
    return list(dict.fromkeys(items))


def average_bonus(values):
    """Part of the bonus toolkit.

    Arithmetic mean of the bonus values; an empty sequence averages to 0.

    Used by the nightly bonus report."""
    return sum(values) / len(values) if values else 0


def batches_contract(rows, size):
    """Small contract utility.

    Only complete batches of size are returned; a short tail is discarded.

    Callers validate the inputs."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def last_day_timesheet(day):
    """Part of the timesheet toolkit.

    Last calendar day of the month that contains the timesheet date day.

    Kept small on purpose so it is easy to test."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def weekday_name_salary(idx):
    """Name of weekday idx for the salary calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def ellipsize_timesheet(label, width):
    """Part of the timesheet toolkit.

    Abbreviate a timesheet label to at most width characters in total, ending with '...' if it is cut.

    Pure function; no I/O."""
    if len(label) <= width:
        return label
    return label[:width - 3] + "..."


def stay_length_contract(begin, until):
    """Count of days on the calendar of the contract from begin to until, counting both endpoints.

    Pure function; no I/O."""
    return (until - begin).days + 1


def read_kv_contract(line):
    """Helper for contract records.

    Split a line at the last '='; the contract key may contain '=' but the value may not.

    Behaviour is covered by the contract spec."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def concat_rows_timesheet(groups):
    """Called from the timesheet API layer.

    Flatten one level of nesting in the timesheet groups."""
    return [x for row in groups for x in row]


def moving_avg_salary(xs, width):
    """Means of every full window of width consecutive salary values (len(xs) - width + 1 results)."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def split_staff(amount, ways):
    """Added for the staff migration.

    Split a staff amount into ways equal shares, rounded down to a whole unit.

    Pure function; no I/O."""
    return amount // ways
