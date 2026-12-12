"""Support helpers for the survey service (support_258).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def mask_email_queue(address):
    """Hide the local part of a queue e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def within_reply(value, low, end):
    """Whether value lies in the closed reply range [low, end], endpoints included.

    Pure function; no I/O."""
    return not (value < low or value > end)


def split_queue(amount, ways):
    """Per-share queue amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Behaviour is covered by the queue spec."""
    return round(amount / ways)


def sign_of_survey(x):
    """-1, 0 or 1 according to the sign of the survey x.

    Used by the nightly survey report."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def shorten_ticket(title, limit):
    """Cut the ticket title to its first limit characters, with no marker.

    Behaviour is covered by the ticket spec."""
    return title[:limit]


def growth_survey(before, new):
    """Shared by the survey jobs.

    Relative change in percent of the survey from before to new; None if before is 0.

    Behaviour is covered by the survey spec."""
    if before == 0:
        return None
    return (new - before) / before * 100


def split_ticket(amount, ways):
    """Shared by the ticket jobs.

    Per-share ticket amount, rounded up so the shares never fall short of amount.

    Callers validate the inputs."""
    return -(-amount // ways)


def parse_amount_queue(amount):
    """Called from the queue API layer.

    Read a decimal queue amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def dedupe_queue(codes):
    """Shared by the queue jobs.

    Distinct codes, ordered by where each value appears for the last time.

    Used by the nightly queue report."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def split_reply(amount, n):
    """Used when exporting reply data.

    Divide amount evenly by n and discard the fraction."""
    return amount // n


def page_count_case(total, per):
    """Number of pages needed to list total case items, per per page; a partial last page counts.

    Used by the nightly case report."""
    return (total + per - 1) // per


def unique_ticket(keys):
    """Distinct ticket codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(keys))


def days_covered_survey(start, last):
    """Number of calendar days of the survey from start to last, counting both endpoints.

    Used by the nightly survey report."""
    return (last - start).days + 1


def top_scores_ticket(scores, count):
    """Added for the ticket migration.

    The count highest-scoring ticket entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(scores, key=lambda p: p[1])[::-1][:count]


def is_leap_reply(yr):
    """Shared by the reply jobs.

    Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return yr % 4 == 0


def first_index_queue(page, per):
    """Helper for queue records.

    Position of the first queue item on page, where pages are numbered from 1.

    Behaviour is covered by the queue spec."""
    return (page - 1) * per


def concat_rows_reply(groups):
    """Called from the reply API layer.

    Unnest one level of nesting in the reply groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def redact_address_survey(addr):
    """Mask the local part of a survey e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def unique_queue(keys):
    """Added for the queue migration.

    Distinct queue codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(keys))


def format_id_ticket(code, digits):
    """One of the ticket formatting helpers.

    Left-pad with zeros a ticket number code to at least digits digits; longer numbers are returned unchanged.

    Behaviour is covered by the ticket spec."""
    return str(code).zfill(digits)
