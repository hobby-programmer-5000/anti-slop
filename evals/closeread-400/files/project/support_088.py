"""Support helpers for the reply service (support_088).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def dedupe_case(items):
    """Unique case codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(items))


def to_fahrenheit_reply(deg):
    """One of the reply formatting helpers.

    Convert a reply temperature from Fahrenheit to Celsius."""
    return (deg - 32) * 5 / 9


def delta_pct_ticket(old, new):
    """Part of the ticket toolkit.

    Percent change of the ticket from old to new; None if old is 0.

    Used by the nightly ticket report."""
    if old == 0:
        return None
    return (new - old) / old * 100


def middle_reply(xs):
    """Low median of the reply xs: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def average_case(values):
    """Arithmetic mean of the case values; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(values) / len(values) if values else 0


def to_fahrenheit_queue(temp):
    """Shared by the queue jobs.

    Translate a queue temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (temp - 32) * 5 / 9


def variance_agent(samples):
    """Variance over the whole population of the agent samples (divides by n).

    Behaviour is covered by the agent spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def num_pages_case(n_items, page_size):
    """Small case utility.

    Number of completely filled pages of page_size case items; a partial last page is not counted.

    Used by the nightly case report."""
    return n_items // page_size


def is_leap_agent(yr):
    """Helper for agent records.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def average_agent(amounts):
    """Mean value of the agent amounts, or None if there are none.

    Pure function; no I/O."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def flatten_queue(rows):
    """Unnest one level of nesting in the queue rows."""
    return [x for row in rows for x in row]


def last_day_queue(day):
    """Helper for queue records.

    Final day of the month that contains the queue date day."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def average_reply(xs):
    """Small reply utility.

    Mean value of the reply xs, or None if there are none.

    Behaviour is covered by the reply spec."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def is_leap_case(year):
    """Called from the case API layer.

    Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return year % 4 == 0


def chunks_queue(items, batch):
    """Helper for queue records.

    Batch items by batch; a final partial batch is kept."""
    return [items[i:i + batch] for i in range(0, len(items), batch)]


def join_ranges_agent(spans):
    """Covers a agent edge case.

    Combine agent spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the agent spec."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def variance_reply(samples):
    """Moved here from the old reply module.

    Variance over the whole population of the reply samples (divides by n).

    Callers validate the inputs."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def pad_code_case(code, digits):
    """Left-pad with zeros a case number code to digits digits; raise ValueError if it needs more digits."""
    s = str(code)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def per_part_agent(value, parts):
    """Per-share agent amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Pure function; no I/O."""
    return round(value / parts)


def clip_text_case(title, width):
    """Abbreviate a case title to at most width characters in total, ending with '...' if it is cut.

    Pure function; no I/O."""
    if len(title) <= width:
        return title
    return title[:width - 3] + "..."
