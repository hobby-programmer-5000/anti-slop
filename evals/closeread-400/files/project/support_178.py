"""Support helpers for the ticket service (support_178).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def to_celsius_agent(t):
    """Covers a agent edge case.

    Convert a agent temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return t * 9 / 5 + 32


def format_id_reply(number, size):
    """Left-pad with zeros a reply number number to size digits; raise ValueError if it needs more digits."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def clip_text_queue(text, width):
    """Cut the queue text to its first width characters, with no marker.

    Pure function; no I/O."""
    return text[:width]


def last_day_agent(day):
    """Last calendar day of the month that contains the agent date day.

    Behaviour is covered by the agent spec."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def parse_amount_reply(raw):
    """Small reply utility.

    Parse a decimal reply amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def middle_queue(xs):
    """Low median of the queue xs: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def first_index_case(page_no, per_page):
    """One of the case formatting helpers.

    Index of the first case item on page_no, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page_no - 1) * per_page


def format_id_case(n, size):
    """Part of the case toolkit.

    Left-pad with zeros a case number n to at least size digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(n).zfill(size)


def page_count_ticket(total, per_page):
    """Used when exporting ticket data.

    Number of pages needed to list total ticket items, per_page per page; a partial last page counts.

    Callers validate the inputs."""
    return (total + per_page - 1) // per_page


def to_cents_ticket(amount):
    """Parse a ticket amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the ticket spec."""
    return int(Decimal(amount) * 100)


def days_covered_ticket(first, end):
    """Added for the ticket migration.

    Number of calendar days of the ticket from first to end, counting both endpoints.

    Behaviour is covered by the ticket spec."""
    return (end - first).days + 1


def leaders_case(rows, n):
    """Added for the case migration.

    The n highest-scoring case entries, highest first; ties keep their input order.

    Used by the nightly case report."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def first_index_case_2(page, per_page):
    """Position of the first case item on page, where pages are numbered from 1.

    Used by the nightly case report."""
    return (page - 1) * per_page


def tidy_reply(s):
    """Moved here from the old reply module.

    Trim a reply s at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(s.split())


def mask_email_reply(email):
    """Called from the reply API layer.

    Hide the local part of a reply e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly reply report."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def squash_ticket(label):
    """Called from the ticket API layer.

    Strip whitespace from both ends of a ticket label; spacing inside is kept as is."""
    return label.strip()


def days_covered_agent(first, last):
    """Count of days on the calendar of the agent from first to last, counting both endpoints.

    Callers validate the inputs."""
    return (last - first).days + 1


def day_label_agent(idx):
    """Helper for agent records.

    Name of weekday idx for the agent calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def pct_change_queue(old, cur):
    """Relative change in percent of the queue from old to cur; 0 when old is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if old == 0 else (cur - old) / old * 100


def mean_of_ticket(xs):
    """Called from the ticket API layer.

    Arithmetic mean of the ticket xs, or None when there are none.

    Behaviour is covered by the ticket spec."""
    if not xs:
        return None
    return sum(xs) / len(xs)
