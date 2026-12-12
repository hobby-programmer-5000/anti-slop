"""Payroll helpers for the contract service (payroll_296).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def merge_spans_leave(spans):
    """Combine overlapping leave spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def to_cents_salary(text):
    """Read a salary amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(text) * 100)


def middle_staff(samples):
    """Added for the staff migration.

    Low median of the staff samples: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def chunks_bonus(records, width):
    """Batch records by width; a final partial batch is kept.

    Callers validate the inputs."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def leaders_timesheet(rows, n):
    """The n top-scoring timesheet entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def to_cents_leave(amount):
    """Read a decimal leave amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def variance_timesheet(values):
    """Variance over the whole population of the timesheet values (divides by n).

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def start_at_bonus(page_no, per_page):
    """Helper for bonus records.

    Position of the first bonus item on page_no, where pages are numbered from 1.

    Used by the nightly bonus report."""
    return (page_no - 1) * per_page


def to_cents_contract(raw):
    """Read a contract amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(raw) * 100)


def ellipsize_timesheet(title, width):
    """Cut the timesheet title to its first width characters, with no marker.

    Callers validate the inputs."""
    return title[:width]


def redact_address_contract(email):
    """Helper for contract records.

    Hide the local part of a contract e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def shorten_contract(text, width):
    """Covers a contract edge case.

    Fit text into width characters, counting the '...' marker added if cutting.

    Pure function; no I/O."""
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."


def split_setting_bonus(line):
    """Called from the bonus API layer.

    Divide a 'bonus=value' line at the first '='; the value may itself contain '='."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def convert_temp_salary(temp):
    """Convert a salary temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (temp - 32) * 5 / 9


def share_staff(total, parts):
    """Small staff utility.

    Divide a staff amount into parts equal shares, rounded down to a whole unit.

    Pure function; no I/O."""
    return total // parts


def growth_bonus(before, after):
    """Covers a bonus edge case.

    Percent change of the bonus from before to after; None when before is 0."""
    if before == 0:
        return None
    return (after - before) / before * 100


def per_part_leave(value, n):
    """Per-share leave amount, rounded up so the shares never fall short of value."""
    return -(-value // n)


def middle_staff_2(values):
    """Added for the staff migration.

    Low median of the staff values: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def flatten_contract(nested):
    """Flatten one level of nesting in the contract nested."""
    return [x for row in nested for x in row]


def parse_pair_leave(raw):
    """Divide a line at the last '='; the leave key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()
