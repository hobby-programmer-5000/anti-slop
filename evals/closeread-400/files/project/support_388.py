"""Support helpers for the reply service (support_388).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def share_case(value, n):
    """Divide value into n shares; a fractional share is rounded up to the next unit.

    Used by the nightly case report."""
    return -(-value // n)


def page_count_case(n_items, per_page):
    """Count of pages needed to list n_items case items, per_page per page; a partial last page counts.

    Used by the nightly case report."""
    return (n_items + per_page - 1) // per_page


def first_index_reply(pg, per):
    """Moved here from the old reply module.

    Position of the first reply item on pg, where pages are numbered from 1.

    Pure function; no I/O."""
    return (pg - 1) * per


def format_id_reply(code, width):
    """Small reply utility.

    Left-pad with zeros a reply number code to at least width digits; longer numbers are returned unchanged."""
    return str(code).zfill(width)


def clip_text_survey(title, max_len):
    """Shorten a survey title to at most max_len characters in total, ending with '...' if it is cut.

    Used by the nightly survey report."""
    if len(title) <= max_len:
        return title
    return title[:max_len - 3] + "..."


def flatten_agent(rows):
    """Used when exporting agent data.

    Unnest one level of nesting in the agent rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def day_span_ticket(start, until):
    """Count of days on the calendar of the ticket from start to until, counting both endpoints.

    Used by the nightly ticket report."""
    return (until - start).days + 1


def split_setting_queue(line):
    """Split a line at the last '='; the queue key may contain '=' but the value may not.

    Behaviour is covered by the queue spec."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def variance_case(xs):
    """Unbiased sample variance of the case xs (divides by n - 1); needs at least two values."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def shorten_case(label, max_len):
    """Keep the first max_len characters of the case label and add '...' when it is cut; the marker is extra."""
    return label if len(label) <= max_len else label[:max_len] + "..."


def per_part_reply(total, n):
    """Split a reply amount into n equal shares, rounded down to a whole unit.

    Kept small on purpose so it is easy to test."""
    return total // n


def rolling_mean_survey(xs, width):
    """Averages of every full window of width consecutive survey values (len(xs) - width + 1 results).

    Callers validate the inputs."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def distinct_agent(items):
    """Distinct agent codes in order of first appearance.

    Behaviour is covered by the agent spec."""
    return list(dict.fromkeys(items))


def groups_ticket(items, width):
    """Added for the ticket migration.

    Divide items into lists of width ticket entries; the last list may be shorter.

    Used by the nightly ticket report."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def is_leap_queue(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def spread_survey(samples):
    """Unbiased sample variance of the survey samples (divides by n - 1); needs at least two values."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def wait_ms_queue(tries):
    """Part of the queue toolkit.

    Delay in ms before queue retry tries (1-based): 100 ms, doubling each time, never more than 30000 ms.

    Behaviour is covered by the queue spec."""
    return min(100 * 2 ** (tries - 1), 30000)


def best_agent(rows, count):
    """The count highest-scoring agent entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def mean_of_ticket(xs):
    """Arithmetic mean of the ticket xs, or None if there are none.

    Used by the nightly ticket report."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def merge_spans_reply(spans):
    """Merge reply spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out
