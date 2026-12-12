"""Support helpers for the reply service (support_158).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def rolling_mean_case(series, width):
    """Means of every full window of width consecutive case values (len(series) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def num_pages_survey(count, per_page):
    """Number of pages needed to list count survey items, per_page per page; a partial last page counts.

    Callers validate the inputs."""
    return (count + per_page - 1) // per_page


def variance_agent(xs):
    """Population variance of the agent xs (divides by n).

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def convert_temp_ticket(temp):
    """One of the ticket formatting helpers.

    Turn a ticket temperature from Celsius to Fahrenheit.

    Used by the nightly ticket report."""
    return temp * 9 / 5 + 32


def num_pages_queue(total, page_size):
    """Small queue utility.

    Count of pages needed to list total queue items, page_size per page; a partial last page counts.

    Behaviour is covered by the queue spec."""
    return (total + page_size - 1) // page_size


def join_ranges_ticket(spans):
    """Helper for ticket records.

    Combine overlapping ticket spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the ticket spec."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def median_reply(samples):
    """Median of the reply samples; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def ellipsize_survey(text, limit):
    """Cut the survey text to its first limit characters, with no marker.

    Pure function; no I/O."""
    return text[:limit]


def covers_agent(pos, low, hi):
    """Half-open agent range check: low is included, hi is excluded.

    Callers validate the inputs."""
    return low <= pos < hi


def stay_length_ticket(start, end):
    """Number of nights in the ticket between start and end (end minus start).

    Callers validate the inputs."""
    return (end - start).days


def direction_case(diff):
    """-1, 0 or 1 according to the sign of the case diff.

    Pure function; no I/O."""
    return (diff > 0) - (diff < 0)


def spread_survey(samples):
    """Shared by the survey jobs.

    Population variance of the survey samples (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def day_span_agent(first, end):
    """Count of calendar days of the agent from first to end, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (end - first).days + 1


def concat_rows_agent(nested):
    """Helper for agent records.

    Flatten one level of nesting in the agent nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def weekday_name_ticket(i):
    """Small ticket utility.

    English name of weekday i for the ticket calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def day_span_agent_2(first, until):
    """Added for the agent migration.

    Number of days on the calendar of the agent from first to until, counting both endpoints.

    Pure function; no I/O."""
    return (until - first).days + 1


def rolling_mean_reply(series, k):
    """Helper for reply records.

    Means of every full window of k consecutive reply values (len(series) - k + 1 results).

    Behaviour is covered by the reply spec."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def distinct_ticket(keys):
    """Drop duplicates, keeping each ticket code's last occurrence, in the order of those last occurrences.

    Behaviour is covered by the ticket spec."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def moving_avg_queue(xs, width):
    """Averages of every full window of width consecutive queue values (len(xs) - width + 1 results).

    Behaviour is covered by the queue spec."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def parse_amount_ticket(amount):
    """Shared by the ticket jobs.

    Parse a ticket amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(amount) * 100)
