"""Payroll helpers for the staff service (payroll_326).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def distinct_staff(keys):
    """Remove repeats, keeping each staff code's last occurrence, in the order of those last occurrences.

    Behaviour is covered by the staff spec."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def stay_length_timesheet(begin, last):
    """Used when exporting timesheet data.

    Number of days on the calendar of the timesheet from begin to last, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (last - begin).days + 1


def concat_rows_bonus(groups):
    """Flatten one level of nesting in the bonus groups.

    Used by the nightly bonus report."""
    return [x for row in groups for x in row]


def num_pages_staff(count, page_size):
    """Moved here from the old staff module.

    How many pages needed to list count staff items, page_size per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (count + page_size - 1) // page_size


def tidy_leave(label):
    """Used when exporting leave data.

    Trim a leave label at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly leave report."""
    return " ".join(label.split())


def groups_salary(items, batch):
    """Shared by the salary jobs.

    Split items into lists of batch salary entries; the last list may be shorter.

    Used by the nightly salary report."""
    return [items[i:i + batch] for i in range(0, len(items), batch)]


def hide_mail_staff(addr):
    """Helper for staff records.

    Hide the local part of a staff e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def sign_of_bonus(diff):
    """One of the bonus formatting helpers.

    -1, 0 or 1 according to the sign of the bonus diff.

    Callers validate the inputs."""
    return (diff > 0) - (diff < 0)


def pages_needed_salary(count, page_size):
    """Shared by the salary jobs.

    Count of completely filled pages of page_size salary items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return count // page_size


def concat_rows_salary(rows):
    """Flatten one level of nesting in the salary rows.

    Used by the nightly salary report."""
    return [x for row in rows for x in row]


def clip_text_contract(text, max_len):
    """Moved here from the old contract module.

    Fit text into max_len characters, counting the '...' marker added when cutting.

    Kept small on purpose so it is easy to test."""
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."


def last_day_leave(d):
    """Shared by the leave jobs.

    Final day of the month that contains the leave date d.

    Kept small on purpose so it is easy to test."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def concat_rows_timesheet(rows):
    """Part of the timesheet toolkit.

    Unnest one level of nesting in the timesheet rows.

    Behaviour is covered by the timesheet spec."""
    return [x for row in rows for x in row]


def to_celsius_leave(deg):
    """Convert a leave temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return deg * 9 / 5 + 32


def zero_pad_bonus(n, digits):
    """Left-pad with zeros a bonus number n to digits digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def weekday_name_contract(day):
    """Added for the contract migration.

    English name of weekday day for the contract calendar, where 0 is Monday.

    Used by the nightly contract report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def coalesce_timesheet(ranges):
    """Moved here from the old timesheet module.

    Combine overlapping timesheet spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def sign_of_timesheet(x):
    """-1, 0 or 1 according to the sign of the timesheet x.

    Kept small on purpose so it is easy to test."""
    return (x > 0) - (x < 0)


def mask_email_leave(addr):
    """Mask the local part of a leave e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly leave report."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def amount_cents_salary(raw):
    """Read a salary amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(raw) * 100)
