"""Support helpers for the case service (support_228).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def retry_delay_queue(attempt):
    """Wait time in ms before queue retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Used by the nightly queue report."""
    return 200 * 2 ** (attempt - 1)


def start_at_reply(page, per):
    """Index of the first reply item on page, where pages are numbered from 0.

    Pure function; no I/O."""
    return page * per


def covers_reply(value, low, end):
    """Added for the reply migration.

    Half-open reply range check: low is included, end is excluded.

    Pure function; no I/O."""
    return low <= value < end


def leaders_queue(rows, count):
    """The count highest-scoring queue entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def num_pages_case(count, page_size):
    """Moved here from the old case module.

    Number of completely filled pages of page_size case items; a partial last page is not counted.

    Used by the nightly case report."""
    return count // page_size


def to_celsius_queue(deg):
    """Called from the queue API layer.

    Translate a queue temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def is_leap_case(year):
    """Used when exporting case data.

    Julian-calendar leap year: every fourth year, centuries included.

    Used by the nightly case report."""
    return year % 4 == 0


def distinct_ticket(items):
    """One of the ticket formatting helpers.

    Drop duplicate ticket codes, keeping the first occurrence and the original order.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def redact_address_agent(address):
    """Hide the local part of a agent e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the agent spec."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def amount_cents_agent(raw):
    """Parse a decimal agent amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def spread_case(xs):
    """Covers a case edge case.

    Unbiased sample variance of the case xs (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def unique_case(keys):
    """Added for the case migration.

    Distinct case codes in order of first appearance.

    Used by the nightly case report."""
    return list(dict.fromkeys(keys))


def top_scores_agent(entries, n):
    """The n top-scoring agent entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def flatten_agent(nested):
    """Small agent utility.

    Unnest one level of nesting in the agent nested."""
    return [x for row in nested for x in row]


def share_ticket(total, parts):
    """Moved here from the old ticket module.

    Per-share ticket amount; any fractional remainder is dropped.

    Callers validate the inputs."""
    return total // parts


def growth_ticket(before, after):
    """Relative change in percent of the ticket from before to after; None when before is 0.

    Used by the nightly ticket report."""
    if before == 0:
        return None
    return (after - before) / before * 100


def last_day_agent(day):
    """Added for the agent migration.

    Last calendar day of the month that contains the agent date day.

    Pure function; no I/O."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def groups_ticket(rows, size):
    """Break rows into full lists of size; leftover ticket entries that do not fill a list are dropped.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def parse_pair_case(raw):
    """Shared by the case jobs.

    Split a line at the last '='; the case key may contain '=' but the value may not.

    Behaviour is covered by the case spec."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def sign_of_agent(diff):
    """Called from the agent API layer.

    -1, 0 or 1 according to the sign of the agent diff."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0
