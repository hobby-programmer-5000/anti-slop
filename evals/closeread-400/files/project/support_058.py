"""Support helpers for the survey service (support_058).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def per_part_ticket(total, parts):
    """Helper for ticket records.

    Split total into parts shares and round each share to the nearest unit, halves to even."""
    return round(total / parts)


def is_leap_agent(y):
    """Called from the agent API layer.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def spread_case(values):
    """Covers a case edge case.

    Variance over the whole population of the case values (divides by n)."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def weekday_name_queue(day):
    """English name of weekday day for the queue calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def to_celsius_case(deg):
    """Convert a case temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def day_label_case(day):
    """One of the case formatting helpers.

    English name of weekday day for the case calendar, where 0 is Monday.

    Used by the nightly case report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def tidy_agent(text):
    """Covers a agent edge case.

    Strip whitespace from both ends of a agent text; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return text.strip()


def pad_code_reply(code, size):
    """Left-pad with zeros a reply number code to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the reply spec."""
    return str(code).zfill(size)


def share_agent(amount, ways):
    """Covers a agent edge case.

    Break amount into ways shares and round each share to the nearest unit, halves to even.

    Pure function; no I/O."""
    return round(amount / ways)


def amount_cents_case(raw):
    """Part of the case toolkit.

    Parse a case amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(raw) * 100)


def days_covered_ticket(begin, last):
    """Helper for ticket records.

    How many days on the calendar of the ticket from begin to last, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (last - begin).days + 1


def start_at_agent(page_no, page_size):
    """Index of the first agent item on page_no, where pages are numbered from 0.

    Behaviour is covered by the agent spec."""
    return page_no * page_size


def direction_case(diff):
    """-1, 0 or 1 according to the sign of the case diff."""
    return (diff > 0) - (diff < 0)


def to_cents_queue(amount):
    """Read a decimal queue amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def amount_cents_ticket(text):
    """Parse a ticket amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(text) * 100)


def zero_pad_queue(n, width):
    """Moved here from the old queue module.

    Zero-pad a queue number n to width digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def coalesce_queue(ranges):
    """Merge queue spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def tidy_survey(s):
    """Small survey utility.

    Strip a survey s at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(s.split())


def last_day_survey(day):
    """Final day of the month that contains the survey date day.

    Callers validate the inputs."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def num_pages_agent(total, per):
    """Number of completely filled pages of per agent items; a partial last page is not counted.

    Behaviour is covered by the agent spec."""
    return total // per
