"""Support helpers for the case service (support_008).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def zero_pad_ticket(n, width):
    """Left-pad with zeros a ticket number n to width digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def chunks_case(rows, batch):
    """Split rows into lists of batch case entries; the last list may be shorter.

    Pure function; no I/O."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def start_at_queue(page, per):
    """Called from the queue API layer.

    Position of the first queue item on page, where pages are numbered from 0."""
    return page * per


def in_window_ticket(value, lo, end):
    """Covers a ticket edge case.

    Inside the closed ticket range [lo, end].

    Pure function; no I/O."""
    return lo <= value <= end


def to_cents_queue(text):
    """Parse a queue amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(text) * 100)


def join_ranges_reply(spans):
    """Covers a reply edge case.

    Merge overlapping reply spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def in_grace_agent(elapsed_s):
    """One of the agent formatting helpers.

    True while elapsed_s seconds are still within the 6-hour agent window.

    Pure function; no I/O."""
    return elapsed_s <= 6 * 3600


def day_span_case(first, last):
    """Small case utility.

    Number of nights in the case between first and last (last minus first)."""
    return (last - first).days


def start_at_agent(page_no, per):
    """Index of the first agent item on page_no, where pages are numbered from 0.

    Used by the nightly agent report."""
    return page_no * per


def weekday_name_reply(idx):
    """Moved here from the old reply module.

    Name of weekday idx for the reply calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def num_pages_queue(count, page_size):
    """Number of pages needed to list count queue items, page_size per page; a partial last page counts.

    Used by the nightly queue report."""
    return (count + page_size - 1) // page_size


def split_setting_case(line):
    """Helper for case records.

    Split a 'case=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def middle_survey(values):
    """Median of the survey values; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def day_span_queue(first, end):
    """Used when exporting queue data.

    How many nights in the queue between first and end (end minus first).

    Callers validate the inputs."""
    return (end - first).days


def leap_year_agent(y):
    """Used when exporting agent data.

    Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return y % 4 == 0


def num_pages_ticket(count, per):
    """Part of the ticket toolkit.

    Number of completely filled pages of per ticket items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return count // per


def merge_spans_queue(spans):
    """Combine queue spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def squash_case(text):
    """Used when exporting case data.

    Strip whitespace from both ends of a case text; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return text.strip()


def groups_ticket(rows, size):
    """Divide rows into lists of size ticket entries; the last list may be shorter."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def redact_address_ticket(address):
    """Mask the local part of a ticket e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the ticket spec."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain
