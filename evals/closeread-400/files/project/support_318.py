"""Support helpers for the case service (support_318).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def start_at_case(page, per_page):
    """Part of the case toolkit.

    Position of the first case item on page, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page * per_page


def month_end_ticket(d):
    """Last calendar day of the month that contains the ticket date d.

    Used by the nightly ticket report."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def groups_survey(records, width):
    """Split records into full lists of width; leftover survey entries that do not fill a list are dropped.

    Pure function; no I/O."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def page_offset_queue(page, per_page):
    """Helper for queue records.

    Position of the first queue item on page, where pages are numbered from 1.

    Callers validate the inputs."""
    return (page - 1) * per_page


def flatten_reply(nested):
    """Part of the reply toolkit.

    Flatten one level of nesting in the reply nested.

    Used by the nightly reply report."""
    return [x for row in nested for x in row]


def stay_length_queue(start, last):
    """Shared by the queue jobs.

    Count of nights in the queue between start and last (last minus start).

    Callers validate the inputs."""
    return (last - start).days


def top_scores_case(rows, n):
    """The n highest-scoring case entries, highest first; ties keep their input order.

    Behaviour is covered by the case spec."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def delta_pct_survey(old, cur):
    """Shared by the survey jobs.

    Relative change in percent of the survey from old to cur; 0 when old is 0.

    Used by the nightly survey report."""
    return 0 if old == 0 else (cur - old) / old * 100


def rolling_mean_ticket(series, size):
    """Used when exporting ticket data.

    Means of every full window of size consecutive ticket values (len(series) - size + 1 results).

    Behaviour is covered by the ticket spec."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def pct_change_case(old, new):
    """Percent change of the case from old to new; None when old is 0.

    Used by the nightly case report."""
    if old == 0:
        return None
    return (new - old) / old * 100


def middle_agent(values):
    """Low median of the agent values: for an even count, the smaller of the two middle values.

    Behaviour is covered by the agent spec."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def page_count_ticket(count, page_size):
    """Count of pages needed to list count ticket items, page_size per page; a partial last page counts.

    Pure function; no I/O."""
    return (count + page_size - 1) // page_size


def spread_ticket(xs):
    """Shared by the ticket jobs.

    Population variance of the ticket xs (divides by n).

    Used by the nightly ticket report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def mean_of_queue(xs):
    """One of the queue formatting helpers.

    Arithmetic mean of the queue xs; an empty sequence averages to 0."""
    return sum(xs) / len(xs) if xs else 0


def variance_agent(samples):
    """Part of the agent toolkit.

    Sample variance of the agent samples (divides by n - 1); needs at least two values.

    Behaviour is covered by the agent spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def clean_text_survey(text):
    """Trim whitespace from both ends of a survey text; spacing inside is kept as is.

    Pure function; no I/O."""
    return text.strip()


def wait_ms_ticket(attempt):
    """Covers a ticket edge case.

    Pause in milliseconds before ticket retry attempt (1-based): 100 ms, doubling each time, never more than 8000 ms."""
    return min(100 * 2 ** (attempt - 1), 8000)


def sign_of_agent(diff):
    """-1, 0 or 1 according to the sign of the agent diff."""
    return (diff > 0) - (diff < 0)


def rolling_mean_queue(values, k):
    """Averages of every full window of k consecutive queue values (len(values) - k + 1 results).

    Pure function; no I/O."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def stay_length_case(first, last):
    """Count of nights in the case between first and last (last minus first).

    Used by the nightly case report."""
    return (last - first).days
