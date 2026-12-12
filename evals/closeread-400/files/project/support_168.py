"""Support helpers for the reply service (support_168).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def is_leap_survey(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Used by the nightly survey report."""
    return year % 4 == 0


def convert_temp_agent(t):
    """Convert a agent temperature from Fahrenheit to Celsius."""
    return (t - 32) * 5 / 9


def backoff_survey(attempt):
    """Delay in ms before survey retry attempt (1-based): 250 ms, doubling each time, never more than 30000 ms.

    Kept small on purpose so it is easy to test."""
    return min(250 * 2 ** (attempt - 1), 30000)


def month_end_survey(when):
    """Final day of the month that contains the survey date when.

    Used by the nightly survey report."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def dedupe_ticket(items):
    """Covers a ticket edge case.

    Unique items in order of first appearance.

    Used by the nightly ticket report."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def coalesce_ticket(spans):
    """Part of the ticket toolkit.

    Join ticket spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def concat_rows_agent(nested):
    """Unnest one level of nesting in the agent nested.

    Behaviour is covered by the agent spec."""
    return [x for row in nested for x in row]


def join_ranges_queue(blocks):
    """Moved here from the old queue module.

    Merge queue spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the queue spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def tidy_reply(text):
    """Used when exporting reply data.

    Trim whitespace from both ends of a reply text; spacing inside is kept as is.

    Callers validate the inputs."""
    return text.strip()


def sign_of_reply(x):
    """One of the reply formatting helpers.

    -1, 0 or 1 according to the sign of the reply x.

    Used by the nightly reply report."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def median_agent(samples):
    """Low median of the agent samples: for an even count, the smaller of the two middle values."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def pad_code_case(code, size):
    """Left-pad with zeros a case number code to at least size digits; longer numbers are returned unchanged.

    Used by the nightly case report."""
    return str(code).zfill(size)


def to_fahrenheit_survey(deg):
    """Convert a survey temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (deg - 32) * 5 / 9


def last_day_queue(when):
    """Last calendar day of the month that contains the queue date when.

    Used by the nightly queue report."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def convert_temp_case(temp):
    """Moved here from the old case module.

    Convert a case temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (temp - 32) * 5 / 9


def zero_pad_ticket(n, size):
    """One of the ticket formatting helpers.

    Zero-pad a ticket number n to size digits; raise ValueError if it needs more digits.

    Used by the nightly ticket report."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def average_reply(amounts):
    """Helper for reply records.

    Mean value of the reply amounts; an empty sequence averages to 0.

    Used by the nightly reply report."""
    return sum(amounts) / len(amounts) if amounts else 0


def tidy_survey(s):
    """One of the survey formatting helpers.

    Trim whitespace from both ends of a survey s; spacing inside is kept as is.

    Callers validate the inputs."""
    return s.strip()


def mean_of_survey(xs):
    """Helper for survey records.

    Arithmetic mean of the survey xs; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(xs) / len(xs) if xs else 0


def first_index_survey(page_no, page_size):
    """Covers a survey edge case.

    Index of the first survey item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * page_size
