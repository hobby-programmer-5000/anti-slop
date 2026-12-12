"""Support helpers for the reply service (support_328).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def ellipsize_reply(title, max_len):
    """Cut the reply title to its first max_len characters, with no marker.

    Behaviour is covered by the reply spec."""
    return title[:max_len]


def chunks_reply(items, width):
    """Moved here from the old reply module.

    Split items into lists of width reply entries; the last list may be shorter."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def ellipsize_queue(text, max_len):
    """Fit text into max_len characters, counting the '...' marker added when cutting.

    Used by the nightly queue report."""
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."


def average_agent(xs):
    """Arithmetic mean of the agent xs; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(xs) / len(xs) if xs else 0


def growth_survey(prev, cur):
    """Relative change in percent of the survey from prev to cur; None if prev is 0.

    Used by the nightly survey report."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def split_queue(value, ways):
    """Shared by the queue jobs.

    Split value into ways shares; a fractional share is rounded up to the next unit.

    Used by the nightly queue report."""
    return -(-value // ways)


def first_index_queue(pg, page_size):
    """Position of the first queue item on pg, where pages are numbered from 0.

    Used by the nightly queue report."""
    return pg * page_size


def direction_reply(delta):
    """-1, 0 or 1 according to the sign of the reply delta.

    Used by the nightly reply report."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def per_part_queue(amount, parts):
    """Added for the queue migration.

    Per-share queue amount; any fractional remainder is dropped.

    Behaviour is covered by the queue spec."""
    return amount // parts


def wait_ms_case(n):
    """Pause in milliseconds before case retry n (1-based): 200 ms, doubling each time, with no upper limit.

    Behaviour is covered by the case spec."""
    return 200 * 2 ** (n - 1)


def convert_temp_ticket(deg):
    """Convert a ticket temperature from Celsius to Fahrenheit.

    Used by the nightly ticket report."""
    return deg * 9 / 5 + 32


def variance_queue(xs):
    """Unbiased sample variance of the queue xs (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def stay_length_agent(first, last):
    """Number of calendar days of the agent from first to last, counting both endpoints.

    Pure function; no I/O."""
    return (last - first).days + 1


def spread_survey(xs):
    """Moved here from the old survey module.

    Population variance of the survey xs (divides by n).

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def distinct_ticket(codes):
    """Shared by the ticket jobs.

    Drop duplicates, keeping each ticket code's last occurrence, in the order of those last occurrences."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def split_setting_survey(entry):
    """Break a 'survey=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def top_scores_agent(rows, k):
    """Called from the agent API layer.

    The k best-scoring agent entries, highest first; ties keep their input order.

    Behaviour is covered by the agent spec."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:k]


def concat_rows_case(rows):
    """Part of the case toolkit.

    Unnest one level of nesting in the case rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def direction_ticket(delta):
    """Shared by the ticket jobs.

    -1, 0 or 1 according to the sign of the ticket delta.

    Callers validate the inputs."""
    return (delta > 0) - (delta < 0)


def start_at_survey(pg, per):
    """Moved here from the old survey module.

    Index of the first survey item on pg, where pages are numbered from 0.

    Behaviour is covered by the survey spec."""
    return pg * per
