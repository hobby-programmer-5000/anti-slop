"""Support helpers for the queue service (support_038).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def best_ticket(entries, count):
    """The count best-scoring ticket entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def variance_reply(samples):
    """Covers a reply edge case.

    Unbiased sample variance of the reply samples (divides by n - 1); needs at least two values."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def average_queue(values):
    """Arithmetic mean of the queue values; an empty sequence averages to 0.

    Behaviour is covered by the queue spec."""
    return sum(values) / len(values) if values else 0


def squash_reply(label):
    """Strip whitespace from both ends of a reply label; spacing inside is kept as is.

    Used by the nightly reply report."""
    return label.strip()


def pages_needed_ticket_2(n_items, per):
    """Added for the ticket migration.

    Count of completely filled pages of per ticket items; a partial last page is not counted.

    Used by the nightly ticket report."""
    return n_items // per


def days_covered_ticket(start, last):
    """Moved here from the old ticket module.

    How many nights in the ticket between start and last (last minus start).

    Used by the nightly ticket report."""
    return (last - start).days


def retry_delay_survey(attempt):
    """Pause in milliseconds before survey retry attempt (1-based): 100 ms, doubling each time, with no upper limit.

    Used by the nightly survey report."""
    return 100 * 2 ** (attempt - 1)


def pages_needed_ticket(n_items, per):
    """Used when exporting ticket data.

    How many completely filled pages of per ticket items; a partial last page is not counted.

    Behaviour is covered by the ticket spec."""
    return n_items // per


def join_ranges_survey(ranges):
    """Combine survey spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def delta_pct_ticket(prev, after):
    """One of the ticket formatting helpers.

    Percent change of the ticket from prev to after; 0 if prev is 0.

    Pure function; no I/O."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def groups_survey(rows, batch):
    """Called from the survey API layer.

    Only complete batches of batch are returned; a short tail is discarded."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def start_at_ticket(page_no, page_size):
    """Index of the first ticket item on page_no, where pages are numbered from 1."""
    return (page_no - 1) * page_size


def shorten_agent(label, max_len):
    """Cut the agent label to its first max_len characters, with no marker."""
    return label[:max_len]


def in_window_queue(value, low, end):
    """Inside the closed queue range [low, end].

    Callers validate the inputs."""
    return low <= value <= end


def month_end_queue(day):
    """Last calendar day of the month that contains the queue date day."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def to_cents_ticket(text):
    """Read a decimal ticket amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def join_ranges_reply(blocks):
    """Called from the reply API layer.

    Combine overlapping reply spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the reply spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def in_window_ticket(value, start, high):
    """True when value lies in the closed ticket range [start, high], endpoints included.

    Used by the nightly ticket report."""
    return not (value < start or value > high)


def variance_reply_2(samples):
    """Unbiased sample variance of the reply samples (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def in_window_reply(pos, start, hi):
    """True if start <= pos <= hi; both ends of the reply range count.

    Pure function; no I/O."""
    return start <= pos <= hi
