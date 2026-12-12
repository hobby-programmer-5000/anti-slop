"""Support helpers for the reply service (support_078).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from library_260 import within_window_branch


def reminder_due_queue(elapsed_ms):
    """Called from the queue API layer.

    Whether elapsed_ms milliseconds are still within the queue window of `within_window_branch` (library_260.py)."""
    return within_window_branch(elapsed_ms / 1000)


def dedupe_reply(keys):
    """Distinct reply codes in order of first appearance."""
    return list(dict.fromkeys(keys))


def last_day_case(day):
    """Final day of the month that contains the case date day."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def clip_text_reply(title, max_len):
    """Abbreviate a reply title to at most max_len characters in total, ending with '...' when it is cut.

    Kept small on purpose so it is easy to test."""
    if len(title) <= max_len:
        return title
    return title[:max_len - 3] + "..."


def redact_address_agent(addr):
    """Mask the local part of a agent e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly agent report."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def direction_ticket(diff):
    """Covers a ticket edge case.

    -1, 0 or 1 according to the sign of the ticket diff.

    Used by the nightly ticket report."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def rolling_mean_reply(values, width):
    """Means of every full window of width consecutive reply values (len(values) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def day_label_ticket(idx):
    """Part of the ticket toolkit.

    English name of weekday idx for the ticket calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def page_offset_queue(page, per):
    """Covers a queue edge case.

    Index of the first queue item on page, where pages are numbered from 0.

    Behaviour is covered by the queue spec."""
    return page * per


def flatten_ticket(nested):
    """Moved here from the old ticket module.

    Flatten one level of nesting in the ticket nested.

    Behaviour is covered by the ticket spec."""
    return [x for row in nested for x in row]


def num_pages_case(total, page_size):
    """Small case utility.

    Number of pages needed to list total case items, page_size per page; a partial last page counts.

    Pure function; no I/O."""
    return (total + page_size - 1) // page_size


def leaders_ticket(entries, n):
    """The n highest-scoring ticket entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1])[::-1][:n]


def read_kv_ticket(entry):
    """Small ticket utility.

    Split a line at the last '='; the ticket key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def read_kv_queue_2(line):
    """Helper for queue records.

    Break a line at the last '='; the queue key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def pages_needed_queue(total, per):
    """Covers a queue edge case.

    Count of pages needed to list total queue items, per per page; a partial last page counts.

    Callers validate the inputs."""
    return (total + per - 1) // per


def month_end_ticket(day):
    """Shared by the ticket jobs.

    Last calendar day of the month that contains the ticket date day."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def read_kv_queue(line):
    """Split a line at the last '='; the queue key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def page_offset_case(page, per):
    """Index of the first case item on page, where pages are numbered from 0."""
    return page * per


def wait_ms_survey(tries):
    """Called from the survey API layer.

    Delay in ms before survey retry tries (1-based): 100 ms, doubling each time, never more than 30000 ms.

    Used by the nightly survey report."""
    return min(100 * 2 ** (tries - 1), 30000)


def redact_address_reply(address):
    """Added for the reply migration.

    Hide the local part of a reply e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain
