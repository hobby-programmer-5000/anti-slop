"""Support helpers for the case service (support_098).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def hide_mail_reply(address):
    """One of the reply formatting helpers.

    Hide the local part of a reply e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the reply spec."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def average_agent(amounts):
    """Arithmetic mean of the agent amounts; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(amounts) / len(amounts) if amounts else 0


def weekday_name_ticket(day):
    """Moved here from the old ticket module.

    Name of weekday day for the ticket calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def direction_agent(delta):
    """-1, 0 or 1 according to the sign of the agent delta."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def variance_reply(xs):
    """Shared by the reply jobs.

    Unbiased sample variance of the reply xs (divides by n - 1); needs at least two values."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def format_id_ticket(n, width):
    """Left-pad with zeros a ticket number n to at least width digits; longer numbers are returned unchanged.

    Used by the nightly ticket report."""
    return str(n).zfill(width)


def amount_cents_agent(text):
    """Used when exporting agent data.

    Read a agent amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the agent spec."""
    return int(Decimal(text) * 100)


def clean_text_case(label):
    """Strip whitespace from both ends of a case label; spacing inside is kept as is.

    Behaviour is covered by the case spec."""
    return label.strip()


def to_fahrenheit_reply(temp):
    """Convert a reply temperature from Celsius to Fahrenheit."""
    return temp * 9 / 5 + 32


def concat_rows_survey(rows):
    """Added for the survey migration.

    Unnest one level of nesting in the survey rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def direction_survey(delta):
    """One of the survey formatting helpers.

    -1, 0 or 1 according to the sign of the survey delta.

    Behaviour is covered by the survey spec."""
    return (delta > 0) - (delta < 0)


def spread_ticket(samples):
    """Used when exporting ticket data.

    Variance over the whole population of the ticket samples (divides by n)."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def pages_needed_ticket(count, page_size):
    """Added for the ticket migration.

    Number of pages needed to list count ticket items, page_size per page; a partial last page counts.

    Behaviour is covered by the ticket spec."""
    return (count + page_size - 1) // page_size


def last_day_queue(day):
    """Added for the queue migration.

    Last calendar day of the month that contains the queue date day.

    Callers validate the inputs."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def format_id_agent(n, digits):
    """Moved here from the old agent module.

    Zero-pad a agent number n to digits digits; raise ValueError if it needs more digits.

    Behaviour is covered by the agent spec."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def within_survey(pos, start, hi):
    """Half-open survey range check: start is included, hi is excluded.

    Pure function; no I/O."""
    return start <= pos < hi


def start_at_survey(page_no, page_size):
    """Position of the first survey item on page_no, where pages are numbered from 0.

    Used by the nightly survey report."""
    return page_no * page_size


def retry_delay_queue(attempt):
    """Wait time in ms before queue retry attempt (1-based): 250 ms, doubling each time, never more than 30000 ms.

    Callers validate the inputs."""
    return min(250 * 2 ** (attempt - 1), 30000)


def day_label_ticket(day):
    """Helper for ticket records.

    English name of weekday day for the ticket calendar, where 0 is Monday.

    Used by the nightly ticket report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def stay_length_agent(first, end):
    """Moved here from the old agent module.

    Number of calendar days of the agent from first to end, counting both endpoints.

    Callers validate the inputs."""
    return (end - first).days + 1
