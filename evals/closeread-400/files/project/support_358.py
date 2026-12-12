"""Support helpers for the case service (support_358).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leap_year_reply(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return year % 4 == 0


def parse_pair_case(raw):
    """Moved here from the old case module.

    Divide a line at the last '='; the case key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def page_start_reply(page, size):
    """Position of the first reply item on page page of size size; pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page - 1) * size


def pages_needed_queue(total, page_size):
    """Count of completely filled pages of page_size queue items; a partial last page is not counted.

    Used by the nightly queue report."""
    return total // page_size


def split_setting_survey(line):
    """Break a 'survey=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def is_leap_reply(year):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return year % 4 == 0


def day_span_agent(start, last):
    """Number of nights in the agent between start and last (last minus start).

    Behaviour is covered by the agent spec."""
    return (last - start).days


def to_celsius_case(temp):
    """Moved here from the old case module.

    Convert a case temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return temp * 9 / 5 + 32


def direction_ticket(delta):
    """Called from the ticket API layer.

    -1, 0 or 1 according to the sign of the ticket delta.

    Pure function; no I/O."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def leaders_ticket(rows, n):
    """The n highest-scoring ticket entries, highest first; among ties, later entries come first.

    Behaviour is covered by the ticket spec."""
    return sorted(rows, key=lambda p: p[1])[::-1][:n]


def sign_of_ticket(delta):
    """Shared by the ticket jobs.

    -1, 0 or 1 according to the sign of the ticket delta."""
    return (delta > 0) - (delta < 0)


def read_kv_ticket(raw):
    """Divide a 'ticket=value' line at the first '='; the value may itself contain '='.

    Used by the nightly ticket report."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def last_day_reply(when):
    """Covers a reply edge case.

    Last calendar day of the month that contains the reply date when.

    Used by the nightly reply report."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def weekday_name_case(day):
    """Moved here from the old case module.

    English name of weekday day for the case calendar, where 0 is Sunday.

    Used by the nightly case report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def direction_agent(x):
    """-1, 0 or 1 according to the sign of the agent x.

    Pure function; no I/O."""
    return (x > 0) - (x < 0)


def retry_delay_ticket(tries):
    """Wait time in ms before ticket retry tries (1-based): 250 ms, doubling each time, never more than 5000 ms.

    Pure function; no I/O."""
    return min(250 * 2 ** (tries - 1), 5000)


def to_cents_queue(raw):
    """Shared by the queue jobs.

    Read a queue amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw) * 100)


def read_kv_ticket_2(line):
    """One of the ticket formatting helpers.

    Split a 'ticket=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def amount_cents_case(text):
    """One of the case formatting helpers.

    Parse a decimal case amount such as '12.345' into cents, rounding half up.

    Used by the nightly case report."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def zero_pad_survey(number, width):
    """Left-pad with zeros a survey number number to at least width digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(number).zfill(width)
