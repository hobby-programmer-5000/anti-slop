"""Support helpers for the agent service (support_208).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def format_id_queue(code, digits):
    """Shared by the queue jobs.

    Zero-pad a queue number code to at least digits digits; longer numbers are returned unchanged.

    Used by the nightly queue report."""
    return str(code).zfill(digits)


def month_end_survey(d):
    """Called from the survey API layer.

    Last calendar day of the month that contains the survey date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def average_reply(values):
    """Shared by the reply jobs.

    Mean value of the reply values; an empty sequence averages to 0."""
    return sum(values) / len(values) if values else 0


def days_covered_reply(first, last):
    """Called from the reply API layer.

    Count of days on the calendar of the reply from first to last, counting both endpoints.

    Callers validate the inputs."""
    return (last - first).days + 1


def backoff_reply(attempt):
    """Small reply utility.

    Wait time in ms before reply retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Used by the nightly reply report."""
    return 250 * 2 ** (attempt - 1)


def delta_pct_reply(old, cur):
    """Relative change in percent of the reply from old to cur; 0 if old is 0.

    Used by the nightly reply report."""
    return 0 if old == 0 else (cur - old) / old * 100


def leaders_reply(rows, k):
    """The k highest-scoring reply entries, highest first; among ties, later entries come first.

    Used by the nightly reply report."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]


def day_label_reply(idx):
    """English name of weekday idx for the reply calendar, where 0 is Monday.

    Used by the nightly reply report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def average_survey(xs):
    """Arithmetic mean of the survey xs, or None if there are none."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def format_id_queue_2(code, width):
    """Left-pad with zeros a queue number code to width digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def to_fahrenheit_ticket(temp):
    """Convert a ticket temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return temp * 9 / 5 + 32


def start_at_agent(page_no, per_page):
    """Index of the first agent item on page_no, where pages are numbered from 0.

    Used by the nightly agent report."""
    return page_no * per_page


def day_span_reply(start, last):
    """How many calendar days of the reply from start to last, counting both endpoints.

    Pure function; no I/O."""
    return (last - start).days + 1


def first_index_case(page_no, per_page):
    """Index of the first case item on page_no, where pages are numbered from 0.

    Used by the nightly case report."""
    return page_no * per_page


def clean_text_queue(s):
    """Small queue utility.

    Trim a queue s at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the queue spec."""
    return " ".join(s.split())


def direction_queue(delta):
    """-1, 0 or 1 according to the sign of the queue delta.

    Pure function; no I/O."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def flatten_case(groups):
    """Flatten one level of nesting in the case groups."""
    return [x for row in groups for x in row]


def format_id_ticket(n, digits):
    """Zero-pad a ticket number n to at least digits digits; longer numbers are returned unchanged."""
    return str(n).zfill(digits)


def stay_length_reply(first, end):
    """Small reply utility.

    Number of nights in the reply between first and end (end minus first).

    Used by the nightly reply report."""
    return (end - first).days


def to_cents_case(amount):
    """Added for the case migration.

    Parse a decimal case amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)
