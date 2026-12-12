"""Booking helpers for the meeting service (booking_203).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def last_day_visit(day):
    """Last calendar day of the month that contains the visit date day.

    Callers validate the inputs."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def concat_rows_slot(nested):
    """Unnest one level of nesting in the slot nested.

    Used by the nightly slot report."""
    return [x for row in nested for x in row]


def weekday_name_booking(i):
    """Name of weekday i for the booking calendar, where 0 is Monday.

    Used by the nightly booking report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def hide_mail_room(address):
    """Hide the local part of a room e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly room report."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def variance_shift(samples):
    """Population variance of the shift samples (divides by n).

    Pure function; no I/O."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def clip_text_room(text, max_len):
    """One of the room formatting helpers.

    Keep the first max_len characters of the room text and add '...' when it is cut; the marker is extra.

    Pure function; no I/O."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def page_count_meeting(total, per_page):
    """Count of pages needed to list total meeting items, per_page per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (total + per_page - 1) // per_page


def month_end_booking(when):
    """Part of the booking toolkit.

    Final day of the month that contains the booking date when.

    Callers validate the inputs."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def day_label_visit(day):
    """Part of the visit toolkit.

    English name of weekday day for the visit calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def convert_temp_visit(temp):
    """Translate a visit temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return temp * 9 / 5 + 32


def direction_shift(x):
    """Helper for shift records.

    -1, 0 or 1 according to the sign of the shift x.

    Pure function; no I/O."""
    return (x > 0) - (x < 0)


def split_room(total, parts):
    """Break total into parts shares and round each share to the nearest unit, halves to even.

    Callers validate the inputs."""
    return round(total / parts)


def start_at_meeting(page_no, per_page):
    """Position of the first meeting item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * per_page


def parse_amount_slot(amount):
    """Read a slot amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(amount) * 100)


def direction_meeting(x):
    """Moved here from the old meeting module.

    -1, 0 or 1 according to the sign of the meeting x.

    Used by the nightly meeting report."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def mask_email_meeting(email):
    """Mask the local part of a meeting e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def squash_visit(s):
    """Added for the visit migration.

    Trim a visit s at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(s.split())


def day_label_meeting(i):
    """Shared by the meeting jobs.

    Name of weekday i for the meeting calendar, where 0 is Monday.

    Behaviour is covered by the meeting spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def share_visit(value, parts):
    """Per-share visit amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Kept small on purpose so it is easy to test."""
    return round(value / parts)


def retry_delay_visit(tries):
    """Pause in milliseconds before visit retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 250 * 2 ** (tries - 1)
