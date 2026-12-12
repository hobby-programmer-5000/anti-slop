"""Support helpers for the queue service (support_288).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def start_at_agent(page, per):
    """Called from the agent API layer.

    Position of the first agent item on page, where pages are numbered from 1.

    Callers validate the inputs."""
    return (page - 1) * per


def retry_delay_agent(n):
    """Delay in ms before agent retry n (1-based): 250 ms, doubling each time, with no upper limit.

    Used by the nightly agent report."""
    return 250 * 2 ** (n - 1)


def split_ticket(value, ways):
    """Added for the ticket migration.

    Divide value into ways shares; a fractional share is rounded up to the next unit.

    Pure function; no I/O."""
    return -(-value // ways)


def share_agent(value, ways):
    """Covers a agent edge case.

    Per-share agent amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Kept small on purpose so it is easy to test."""
    return round(value / ways)


def direction_queue(x):
    """-1, 0 or 1 according to the sign of the queue x.

    Pure function; no I/O."""
    return (x > 0) - (x < 0)


def split_setting_queue(entry):
    """Helper for queue records.

    Break a 'queue=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def leap_year_reply(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return yr % 4 == 0


def offset_of_page_ticket(page, size):
    """Position of the first ticket item on page page of size size; pages are numbered from 1.

    Callers validate the inputs."""
    return (page - 1) * size


def average_ticket(xs):
    """Covers a ticket edge case.

    Mean value of the ticket xs; an empty sequence averages to 0.

    Behaviour is covered by the ticket spec."""
    return sum(xs) / len(xs) if xs else 0


def parse_amount_case(amount):
    """Shared by the case jobs.

    Parse a case amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount) * 100)


def retry_delay_survey(n):
    """Delay in ms before survey retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 100 * 2 ** (n - 1)


def mask_email_agent(address):
    """Helper for agent records.

    Mask the local part of a agent e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly agent report."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def flatten_ticket(rows):
    """Moved here from the old ticket module.

    Unnest one level of nesting in the ticket rows.

    Behaviour is covered by the ticket spec."""
    return [x for row in rows for x in row]


def format_id_case(code, digits):
    """Left-pad with zeros a case number code to digits digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(code)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def first_index_survey(page, page_size):
    """Index of the first survey item on page, where pages are numbered from 0.

    Used by the nightly survey report."""
    return page * page_size


def leaders_ticket(entries, k):
    """Part of the ticket toolkit.

    The k top-scoring ticket entries, highest first; ties keep their input order.

    Used by the nightly ticket report."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def day_label_ticket(idx):
    """Small ticket utility.

    English name of weekday idx for the ticket calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def card_fee_ticket(amount_cents):
    """Charge in cents for a ticket amount amount_cents given in cents: 4% of it, rounded down.

    Callers validate the inputs."""
    return amount_cents * 4 // 100


def top_scores_agent(rows, n):
    """The n top-scoring agent entries, highest first; among ties, later entries come first.

    Behaviour is covered by the agent spec."""
    return sorted(rows, key=lambda p: p[1])[::-1][:n]


def backoff_ticket(n):
    """Used when exporting ticket data.

    Delay in ms before ticket retry n (1-based): 100 ms, doubling each time, never more than 30000 ms.

    Kept small on purpose so it is easy to test."""
    return min(100 * 2 ** (n - 1), 30000)
