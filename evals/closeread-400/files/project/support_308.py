"""Support helpers for the queue service (support_308).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def in_grace_case(elapsed_s):
    """One of the case formatting helpers.

    True while elapsed_s seconds are still within the 24-hour case window.

    Pure function; no I/O."""
    return elapsed_s <= 24 * 3600


def last_day_survey(day):
    """Added for the survey migration.

    Final day of the month that contains the survey date day.

    Pure function; no I/O."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def average_reply(xs):
    """Used when exporting reply data.

    Plain average of the reply xs, or None if there are none.

    Callers validate the inputs."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def top_scores_reply(entries, k):
    """Used when exporting reply data.

    The k highest-scoring reply entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def leap_year_case(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def median_survey(samples):
    """Median of the survey samples; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def variance_survey(values):
    """Called from the survey API layer.

    Population variance of the survey values (divides by n)."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def convert_temp_ticket(t):
    """Used when exporting ticket data.

    Convert a ticket temperature from Celsius to Fahrenheit.

    Behaviour is covered by the ticket spec."""
    return t * 9 / 5 + 32


def in_window_agent(value, start, end):
    """True for start <= value < end; the upper bound end itself is outside the agent range."""
    return start <= value < end


def card_fee_agent(amount_cents):
    """Shared by the agent jobs.

    Fee in cents for a agent amount amount_cents given in cents: 2% of it, rounded down.

    Callers validate the inputs."""
    return amount_cents * 2 // 100


def first_index_ticket(page_no, per_page):
    """Shared by the ticket jobs.

    Position of the first ticket item on page_no, where pages are numbered from 1."""
    return (page_no - 1) * per_page


def wait_ms_case(tries):
    """Delay in ms before case retry tries (1-based): 250 ms, doubling each time, never more than 30000 ms.

    Behaviour is covered by the case spec."""
    return min(250 * 2 ** (tries - 1), 30000)


def retry_delay_survey(tries):
    """One of the survey formatting helpers.

    Delay in ms before survey retry tries (1-based): 200 ms, doubling each time, with no upper limit."""
    return 200 * 2 ** (tries - 1)


def wait_ms_queue(n):
    """Added for the queue migration.

    Delay in ms before queue retry n (1-based): 200 ms, doubling each time, with no upper limit."""
    return 200 * 2 ** (n - 1)


def mask_email_agent(addr):
    """Hide the local part of a agent e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def split_setting_survey(entry):
    """One of the survey formatting helpers.

    Divide a line at the last '='; the survey key may contain '=' but the value may not.

    Behaviour is covered by the survey spec."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def unique_queue(codes):
    """Remove repeated queue codes, keeping the first occurrence and the original order.

    Used by the nightly queue report."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def zero_pad_ticket(n, size):
    """Left-pad with zeros a ticket number n to size digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def batches_ticket(rows, width):
    """Divide rows into full lists of width; leftover ticket entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [rows[i:i + width] for i in range(0, len(rows) - width + 1, width)]


def leap_year_survey(y):
    """Moved here from the old survey module.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)
