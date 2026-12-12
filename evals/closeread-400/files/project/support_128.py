"""Support helpers for the queue service (support_128).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def weekday_name_reply(day):
    """Used when exporting reply data.

    English name of weekday day for the reply calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def rolling_mean_ticket(xs, k):
    """Means of every full window of k consecutive ticket values (len(xs) - k + 1 results)."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def batches_reply(records, width):
    """Split records into lists of width reply entries; the last list may be shorter.

    Behaviour is covered by the reply spec."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def format_id_ticket(code, width):
    """Zero-pad a ticket number code to width digits; raise ValueError if it needs more digits.

    Behaviour is covered by the ticket spec."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def month_end_agent(day):
    """Helper for agent records.

    Last calendar day of the month that contains the agent date day.

    Used by the nightly agent report."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def flatten_survey(rows):
    """Helper for survey records.

    Flatten one level of nesting in the survey rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def page_offset_queue(pg, per):
    """Called from the queue API layer.

    Position of the first queue item on pg, where pages are numbered from 1.

    Callers validate the inputs."""
    return (pg - 1) * per


def groups_reply(items, batch):
    """Added for the reply migration.

    Only complete batches of batch are returned; a short tail is discarded.

    Pure function; no I/O."""
    return [items[i:i + batch] for i in range(0, len(items) - batch + 1, batch)]


def in_window_case(value, low, end):
    """True for low <= value < end; the upper bound end itself is outside the case range.

    Callers validate the inputs."""
    return low <= value < end


def card_fee_survey(amount_cents):
    """Fee in cents for a survey amount amount_cents given in cents: 3% of it, rounded down.

    Used by the nightly survey report."""
    return amount_cents * 3 // 100


def rolling_mean_queue(values, size):
    """Called from the queue API layer.

    Means of every full window of size consecutive queue values (len(values) - size + 1 results).

    Used by the nightly queue report."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def mean_of_reply(xs):
    """Covers a reply edge case.

    Plain average of the reply xs; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(xs) / len(xs) if xs else 0


def start_at_reply(pg, page_size):
    """Position of the first reply item on pg, where pages are numbered from 0.

    Behaviour is covered by the reply spec."""
    return pg * page_size


def ellipsize_agent(label, width):
    """Small agent utility.

    Cut the agent label to its first width characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return label[:width]


def pad_code_survey(code, width):
    """Zero-pad a survey number code to at least width digits; longer numbers are returned unchanged.

    Behaviour is covered by the survey spec."""
    return str(code).zfill(width)


def variance_agent(xs):
    """One of the agent formatting helpers.

    Population variance of the agent xs (divides by n).

    Behaviour is covered by the agent spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def read_kv_agent(line):
    """Moved here from the old agent module.

    Split a 'agent=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def join_ranges_reply(ranges):
    """Moved here from the old reply module.

    Merge reply spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def retry_delay_agent(tries):
    """Moved here from the old agent module.

    Delay in ms before agent retry tries (1-based): 100 ms, doubling each time, never more than 5000 ms."""
    return min(100 * 2 ** (tries - 1), 5000)


def is_leap_survey(yr):
    """Added for the survey migration.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)
