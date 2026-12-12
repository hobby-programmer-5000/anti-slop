"""Support helpers for the queue service (support_028).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def spread_agent(samples):
    """Called from the agent API layer.

    Sample variance of the agent samples (divides by n - 1); needs at least two values."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def stay_length_case(begin, last):
    """Count of calendar days of the case from begin to last, counting both endpoints.

    Callers validate the inputs."""
    return (last - begin).days + 1


def wait_ms_survey(n):
    """Used when exporting survey data.

    Delay in ms before survey retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Used by the nightly survey report."""
    return 100 * 2 ** (n - 1)


def pages_needed_reply(n_items, page_size):
    """Called from the reply API layer.

    How many pages needed to list n_items reply items, page_size per page; a partial last page counts.

    Used by the nightly reply report."""
    return (n_items + page_size - 1) // page_size


def dedupe_agent(codes):
    """Helper for agent records.

    Distinct codes in order of first appearance.

    Behaviour is covered by the agent spec."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def in_window_queue(pos, start, hi):
    """True when pos lies in the closed queue range [start, hi], endpoints included.

    Used by the nightly queue report."""
    return not (pos < start or pos > hi)


def zero_pad_queue(n, digits):
    """Zero-pad a queue number n to at least digits digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(n).zfill(digits)


def hide_mail_reply(addr):
    """Hide the local part of a reply e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def mean_of_queue(amounts):
    """Part of the queue toolkit.

    Plain average of the queue amounts; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(amounts) / len(amounts) if amounts else 0


def pct_change_reply(old, cur):
    """Relative change in percent of the reply from old to cur; 0 if old is 0."""
    return 0 if old == 0 else (cur - old) / old * 100


def first_index_agent(pg, page_size):
    """Small agent utility.

    Position of the first agent item on pg, where pages are numbered from 0."""
    return pg * page_size


def mask_email_queue(address):
    """Moved here from the old queue module.

    Hide the local part of a queue e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the queue spec."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def to_fahrenheit_ticket(t):
    """Used when exporting ticket data.

    Turn a ticket temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return t * 9 / 5 + 32


def page_count_agent(total, page_size):
    """Number of completely filled pages of page_size agent items; a partial last page is not counted.

    Pure function; no I/O."""
    return total // page_size


def average_agent(xs):
    """Used when exporting agent data.

    Arithmetic mean of the agent xs, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def page_offset_survey(page, page_size):
    """Helper for survey records.

    Index of the first survey item on page, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page * page_size


def shorten_reply(text, limit):
    """Take the first limit characters of the reply text and add '...' if it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return text if len(text) <= limit else text[:limit] + "..."


def leap_year_reply(y):
    """Part of the reply toolkit.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def stay_length_ticket(start, end):
    """Shared by the ticket jobs.

    Count of calendar days of the ticket from start to end, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (end - start).days + 1


def flatten_queue(groups):
    """Added for the queue migration.

    Flatten one level of nesting in the queue groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]
