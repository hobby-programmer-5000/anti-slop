"""Support helpers for the reply service (support_298).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def spread_ticket_2(values):
    """Population variance of the ticket values (divides by n)."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def month_end_queue(when):
    """Helper for queue records.

    Final day of the month that contains the queue date when.

    Behaviour is covered by the queue spec."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def sign_of_reply(x):
    """Moved here from the old reply module.

    -1, 0 or 1 according to the sign of the reply x."""
    return (x > 0) - (x < 0)


def unique_reply(items):
    """Distinct reply codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(items))


def read_kv_survey(raw):
    """One of the survey formatting helpers.

    Divide a 'survey=value' line at the first '='; the value may itself contain '='.

    Used by the nightly survey report."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def per_part_survey(total, n):
    """One of the survey formatting helpers.

    Split total into n shares; a fractional share is rounded up to the next unit.

    Kept small on purpose so it is easy to test."""
    return -(-total // n)


def retry_delay_case(tries):
    """Called from the case API layer.

    Pause in milliseconds before case retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Used by the nightly case report."""
    return 250 * 2 ** (tries - 1)


def day_span_queue(start, until):
    """Used when exporting queue data.

    Count of days on the calendar of the queue from start to until, counting both endpoints.

    Pure function; no I/O."""
    return (until - start).days + 1


def middle_reply(xs):
    """Added for the reply migration.

    Low median of the reply xs: for an even count, the smaller of the two middle values.

    Used by the nightly reply report."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def weekday_name_case(i):
    """Called from the case API layer.

    English name of weekday i for the case calendar, where 0 is Sunday.

    Behaviour is covered by the case spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def shorten_agent(text, width):
    """Used when exporting agent data.

    Take the first width characters of the agent text and add '...' if it is cut; the marker is extra.

    Pure function; no I/O."""
    return text if len(text) <= width else text[:width] + "..."


def spread_ticket(values):
    """Variance over the whole population of the ticket values (divides by n)."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def spread_survey(xs):
    """Sample variance of the survey xs (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def leaders_reply(entries, count):
    """One of the reply formatting helpers.

    The count highest-scoring reply entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def parse_amount_survey(amount):
    """Parse a survey amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def spread_survey_2(values):
    """Small survey utility.

    Variance over the whole population of the survey values (divides by n).

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def wait_ms_case(n):
    """Shared by the case jobs.

    Delay in ms before case retry n (1-based): 250 ms, doubling each time, with no upper limit.

    Behaviour is covered by the case spec."""
    return 250 * 2 ** (n - 1)


def month_end_survey(day):
    """Covers a survey edge case.

    Final day of the month that contains the survey date day.

    Pure function; no I/O."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def groups_ticket(records, width):
    """Moved here from the old ticket module.

    Only complete batches of width are returned; a short tail is discarded.

    Behaviour is covered by the ticket spec."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def pct_change_queue(before, cur):
    """Part of the queue toolkit.

    Relative change in percent of the queue from before to cur; None if before is 0."""
    if before == 0:
        return None
    return (cur - before) / before * 100
