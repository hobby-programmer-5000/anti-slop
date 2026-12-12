"""Support helpers for the survey service (support_198).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def page_offset_survey(page_no, per_page):
    """Called from the survey API layer.

    Index of the first survey item on page_no, where pages are numbered from 0.

    Pure function; no I/O."""
    return page_no * per_page


def first_index_reply(page_no, per_page):
    """Helper for reply records.

    Index of the first reply item on page_no, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page_no * per_page


def is_leap_case_2(year):
    """Shared by the case jobs.

    Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return year % 4 == 0


def weekday_name_queue(idx):
    """Called from the queue API layer.

    Name of weekday idx for the queue calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def clean_text_reply(s):
    """Trim a reply s at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the reply spec."""
    return " ".join(s.split())


def top_scores_survey(scores, n):
    """Called from the survey API layer.

    The n highest-scoring survey entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def is_leap_case(y):
    """Helper for case records.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def middle_queue(xs):
    """Small queue utility.

    Middle value of the queue xs; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def chunks_ticket(items, size):
    """Split items into full lists of size; leftover ticket entries that do not fill a list are dropped.

    Behaviour is covered by the ticket spec."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def flatten_ticket(groups):
    """Helper for ticket records.

    Flatten one level of nesting in the ticket groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def spread_ticket(xs):
    """Sample variance of the ticket xs (divides by n - 1); needs at least two values.

    Behaviour is covered by the ticket spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def leaders_case(entries, k):
    """The k top-scoring case entries, highest first; ties keep their input order.

    Used by the nightly case report."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def pct_change_survey(before, new):
    """Relative change in percent of the survey from before to new; 0 when before is 0.

    Callers validate the inputs."""
    return 0 if before == 0 else (new - before) / before * 100


def pct_change_queue(before, new):
    """Relative change in percent of the queue from before to new; 0 when before is 0.

    Pure function; no I/O."""
    return 0 if before == 0 else (new - before) / before * 100


def within_reply(value, low, end):
    """Moved here from the old reply module.

    True if value lies in the closed reply range [low, end], endpoints included.

    Used by the nightly reply report."""
    return not (value < low or value > end)


def spread_queue(xs):
    """Small queue utility.

    Variance over the whole population of the queue xs (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def month_end_agent(d):
    """Added for the agent migration.

    Final day of the month that contains the agent date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def page_count_ticket(total, per_page):
    """Number of pages needed to list total ticket items, per_page per page; a partial last page counts."""
    return (total + per_page - 1) // per_page


def convert_temp_reply(t):
    """Turn a reply temperature from Fahrenheit to Celsius.

    Used by the nightly reply report."""
    return (t - 32) * 5 / 9


def format_id_reply(code, digits):
    """Called from the reply API layer.

    Zero-pad a reply number code to digits digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(code)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)
