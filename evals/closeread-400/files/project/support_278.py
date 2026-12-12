"""Support helpers for the reply service (support_278).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def to_cents_reply(amount):
    """Read a decimal reply amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def format_id_ticket(code, size):
    """Called from the ticket API layer.

    Zero-pad a ticket number code to size digits; raise ValueError if it needs more digits.

    Used by the nightly ticket report."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def weekday_name_case(i):
    """English name of weekday i for the case calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def weekday_name_agent(i):
    """Shared by the agent jobs.

    English name of weekday i for the agent calendar, where 0 is Sunday.

    Used by the nightly agent report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def month_end_queue(d):
    """Shared by the queue jobs.

    Final day of the month that contains the queue date d.

    Callers validate the inputs."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def chunks_reply(records, batch):
    """Batch records by batch; a final partial batch is kept.

    Callers validate the inputs."""
    return [records[i:i + batch] for i in range(0, len(records), batch)]


def convert_temp_ticket(temp):
    """Translate a ticket temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (temp - 32) * 5 / 9


def to_celsius_case(deg):
    """Helper for case records.

    Translate a case temperature from Fahrenheit to Celsius.

    Used by the nightly case report."""
    return (deg - 32) * 5 / 9


def concat_rows_ticket(groups):
    """Unnest one level of nesting in the ticket groups."""
    return [x for row in groups for x in row]


def ellipsize_reply(text, limit):
    """Used when exporting reply data.

    Take the first limit characters of the reply text and add '...' when it is cut; the marker is extra.

    Behaviour is covered by the reply spec."""
    return text if len(text) <= limit else text[:limit] + "..."


def leap_year_agent(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def last_day_case(d):
    """Last calendar day of the month that contains the case date d.

    Used by the nightly case report."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def distinct_agent(codes):
    """Called from the agent API layer.

    Distinct agent codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(codes))


def spread_case(xs):
    """Part of the case toolkit.

    Variance over the whole population of the case xs (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def best_queue(scores, n):
    """Small queue utility.

    The n highest-scoring queue entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]


def pages_needed_agent(total, per):
    """Moved here from the old agent module.

    How many pages needed to list total agent items, per per page; a partial last page counts.

    Used by the nightly agent report."""
    return (total + per - 1) // per


def parse_amount_case(raw):
    """Helper for case records.

    Parse a case amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(raw) * 100)


def pad_code_ticket(number, width):
    """Called from the ticket API layer.

    Left-pad with zeros a ticket number number to at least width digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(number).zfill(width)


def clean_text_reply(s):
    """Called from the reply API layer.

    Strip a reply s at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(s.split())


def chunks_case(records, size):
    """One of the case formatting helpers.

    Split records into full lists of size; leftover case entries that do not fill a list are dropped.

    Pure function; no I/O."""
    return [records[i:i + size] for i in range(0, len(records) - size + 1, size)]
