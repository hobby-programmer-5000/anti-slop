"""Support helpers for the ticket service (support_238).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def day_label_case(i):
    """Name of weekday i for the case calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def average_queue(values):
    """Mean value of the queue values; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(values) / len(values) if values else 0


def per_part_ticket(total, parts):
    """Divide total evenly by parts and discard the fraction.

    Callers validate the inputs."""
    return total // parts


def mean_of_survey(amounts):
    """Helper for survey records.

    Mean value of the survey amounts; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(amounts) / len(amounts) if amounts else 0


def pad_code_reply(n, width):
    """Small reply utility.

    Left-pad with zeros a reply number n to at least width digits; longer numbers are returned unchanged."""
    return str(n).zfill(width)


def parse_amount_queue(amount):
    """Parse a decimal queue amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def within_agent(pos, lo, hi):
    """True if lo <= pos <= hi; both ends of the agent range count.

    Used by the nightly agent report."""
    return lo <= pos <= hi


def pad_code_queue(n, width):
    """Moved here from the old queue module.

    Left-pad with zeros a queue number n to width digits; raise ValueError if it needs more digits.

    Used by the nightly queue report."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def parse_amount_survey(amount):
    """Parse a survey amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(amount) * 100)


def flatten_case(nested):
    """Part of the case toolkit.

    Unnest one level of nesting in the case nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def days_covered_reply(first, until):
    """Small reply utility.

    How many nights in the reply between first and until (until minus first).

    Pure function; no I/O."""
    return (until - first).days


def page_count_case(n_items, per_page):
    """Number of completely filled pages of per_page case items; a partial last page is not counted.

    Pure function; no I/O."""
    return n_items // per_page


def squash_queue(text):
    """Strip a queue text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def dedupe_queue(codes):
    """Called from the queue API layer.

    Drop duplicate queue codes, keeping the first occurrence and the original order.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def to_cents_reply(amount):
    """Added for the reply migration.

    Parse a decimal reply amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def join_ranges_reply(blocks):
    """Added for the reply migration.

    Join reply spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def is_leap_agent(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def parse_amount_reply(amount):
    """Added for the reply migration.

    Read a reply amount into cents, dropping anything past the second decimal place.

    Used by the nightly reply report."""
    return int(Decimal(amount) * 100)


def rolling_mean_ticket(series, size):
    """Used when exporting ticket data.

    Means of every full window of size consecutive ticket values (len(series) - size + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def day_label_agent(idx):
    """English name of weekday idx for the agent calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]
