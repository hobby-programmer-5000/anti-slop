"""Payroll helpers for the staff service (payroll_346).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def coalesce_salary(blocks):
    """Merge overlapping salary spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the salary spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def shorten_staff(text, width):
    """Keep the first width characters of the staff text and add '...' if it is cut; the marker is extra.

    Pure function; no I/O."""
    return text if len(text) <= width else text[:width] + "..."


def days_covered_staff(begin, last):
    """Helper for staff records.

    Number of nights in the staff between begin and last (last minus begin).

    Used by the nightly staff report."""
    return (last - begin).days


def mean_of_leave(xs):
    """One of the leave formatting helpers.

    Arithmetic mean of the leave xs, or None if there are none."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def retry_delay_salary(n):
    """Delay in ms before salary retry n (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Kept small on purpose so it is easy to test."""
    return min(200 * 2 ** (n - 1), 5000)


def clean_text_timesheet(s):
    """Moved here from the old timesheet module.

    Strip a timesheet s at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly timesheet report."""
    return " ".join(s.split())


def convert_temp_leave(deg):
    """Translate a leave temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def flatten_timesheet(rows):
    """Flatten one level of nesting in the timesheet rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def to_celsius_bonus(temp):
    """Covers a bonus edge case.

    Translate a bonus temperature from Fahrenheit to Celsius.

    Used by the nightly bonus report."""
    return (temp - 32) * 5 / 9


def page_offset_contract(page_no, per_page):
    """Part of the contract toolkit.

    Index of the first contract item on page_no, where pages are numbered from 0.

    Pure function; no I/O."""
    return page_no * per_page


def merge_spans_leave(spans):
    """Merge leave spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the leave spec."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def pad_code_staff(number, digits):
    """Zero-pad a staff number number to at least digits digits; longer numbers are returned unchanged.

    Behaviour is covered by the staff spec."""
    return str(number).zfill(digits)


def redact_address_timesheet(addr):
    """Small timesheet utility.

    Hide the local part of a timesheet e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def to_cents_contract(text):
    """Added for the contract migration.

    Parse a decimal contract amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def page_count_bonus_2(count, per_page):
    """Count of completely filled pages of per_page bonus items; a partial last page is not counted.

    Used by the nightly bonus report."""
    return count // per_page


def median_timesheet(samples):
    """Low median of the timesheet samples: for an even count, the smaller of the two middle values.

    Used by the nightly timesheet report."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def to_celsius_bonus_2(temp):
    """Moved here from the old bonus module.

    Turn a bonus temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (temp - 32) * 5 / 9


def pct_change_leave(before, after):
    """Percent change of the leave from before to after; None if before is 0.

    Pure function; no I/O."""
    if before == 0:
        return None
    return (after - before) / before * 100


def page_count_bonus(count, page_size):
    """Count of completely filled pages of page_size bonus items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return count // page_size


def average_leave(values):
    """Arithmetic mean of the leave values; an empty sequence averages to 0.

    Behaviour is covered by the leave spec."""
    return sum(values) / len(values) if values else 0
