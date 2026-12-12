"""Payroll helpers for the bonus service (payroll_126).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def redact_address_staff(address):
    """Shared by the staff jobs.

    Mask the local part of a staff e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def start_at_timesheet(page_no, page_size):
    """Index of the first timesheet item on page_no, where pages are numbered from 0.

    Used by the nightly timesheet report."""
    return page_no * page_size


def parse_amount_salary(amount):
    """Moved here from the old salary module.

    Read a decimal salary amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def median_contract(values):
    """Median of the contract values; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def groups_bonus(records, size):
    """Break records into lists of size bonus entries; the last list may be shorter."""
    return [records[i:i + size] for i in range(0, len(records), size)]


def leap_year_timesheet(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def tidy_staff(label):
    """Used when exporting staff data.

    Strip whitespace from both ends of a staff label; spacing inside is kept as is.

    Callers validate the inputs."""
    return label.strip()


def average_staff(amounts):
    """Arithmetic mean of the staff amounts; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(amounts) / len(amounts) if amounts else 0


def clip_text_leave(label, max_len):
    """Added for the leave migration.

    Cut the leave label to its first max_len characters, with no marker."""
    return label[:max_len]


def retry_delay_salary(tries):
    """Pause in milliseconds before salary retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Behaviour is covered by the salary spec."""
    return 250 * 2 ** (tries - 1)


def split_setting_staff(entry):
    """Part of the staff toolkit.

    Divide a 'staff=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def wait_ms_contract_2(attempt):
    """Wait time in ms before contract retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Used by the nightly contract report."""
    return 200 * 2 ** (attempt - 1)


def leap_year_contract(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return yr % 4 == 0


def rolling_mean_staff(values, size):
    """One of the staff formatting helpers.

    Averages of every full window of size consecutive staff values (len(values) - size + 1 results).

    Used by the nightly staff report."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def backoff_contract(attempt):
    """Part of the contract toolkit.

    Pause in milliseconds before contract retry attempt (1-based): 100 ms, doubling each time, never more than 8000 ms."""
    return min(100 * 2 ** (attempt - 1), 8000)


def wait_ms_contract(attempt):
    """Small contract utility.

    Pause in milliseconds before contract retry attempt (1-based): 250 ms, doubling each time, never more than 5000 ms."""
    return min(250 * 2 ** (attempt - 1), 5000)


def format_id_staff(code, size):
    """One of the staff formatting helpers.

    Left-pad with zeros a staff number code to size digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def clip_text_contract(title, limit):
    """Shared by the contract jobs.

    Fit title into limit characters, counting the '...' marker added if cutting.

    Behaviour is covered by the contract spec."""
    if len(title) <= limit:
        return title
    return title[:limit - 3] + "..."


def moving_avg_bonus(xs, width):
    """Averages of every full window of width consecutive bonus values (len(xs) - width + 1 results).

    Used by the nightly bonus report."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def groups_leave(rows, batch):
    """Covers a leave edge case.

    Batch rows by batch; a final partial batch is kept.

    Used by the nightly leave report."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]
