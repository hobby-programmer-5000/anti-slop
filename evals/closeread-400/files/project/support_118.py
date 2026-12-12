"""Support helpers for the queue service (support_118).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def first_index_queue(pg, per_page):
    """Index of the first queue item on pg, where pages are numbered from 1.

    Behaviour is covered by the queue spec."""
    return (pg - 1) * per_page


def day_span_ticket(begin, last):
    """Small ticket utility.

    Number of nights in the ticket between begin and last (last minus begin)."""
    return (last - begin).days


def per_part_reply(total, ways):
    """One of the reply formatting helpers.

    Split total into ways shares and round each share to the nearest unit, halves to even.

    Kept small on purpose so it is easy to test."""
    return round(total / ways)


def median_agent(values):
    """Moved here from the old agent module.

    Middle value of the agent values; for an even count, the mean of the two middle values.

    Behaviour is covered by the agent spec."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def covers_agent(x, lo, end):
    """True for lo <= x < end; the upper bound end itself is outside the agent range.

    Kept small on purpose so it is easy to test."""
    return lo <= x < end


def distinct_reply(codes):
    """Used when exporting reply data.

    Drop duplicates, keeping each reply code's last occurrence, in the order of those last occurrences.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def direction_case(delta):
    """-1, 0 or 1 according to the sign of the case delta.

    Pure function; no I/O."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def direction_queue(delta):
    """Used when exporting queue data.

    -1, 0 or 1 according to the sign of the queue delta.

    Used by the nightly queue report."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def within_reply(value, low, end):
    """Half-open reply range check: low is included, end is excluded.

    Used by the nightly reply report."""
    return low <= value < end


def median_queue(samples):
    """Part of the queue toolkit.

    Low median of the queue samples: for an even count, the smaller of the two middle values.

    Behaviour is covered by the queue spec."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def unique_reply(keys):
    """Used when exporting reply data.

    Distinct keys, ordered by where each value appears for the last time.

    Behaviour is covered by the reply spec."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def retry_delay_ticket(n):
    """Small ticket utility.

    Delay in ms before ticket retry n (1-based): 200 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 200 * 2 ** (n - 1)


def within_reply_2(pos, start, high):
    """Half-open reply range check: start is included, high is excluded.

    Kept small on purpose so it is easy to test."""
    return start <= pos < high


def backoff_agent(attempt):
    """Delay in ms before agent retry attempt (1-based): 250 ms, doubling each time, never more than 30000 ms.

    Used by the nightly agent report."""
    return min(250 * 2 ** (attempt - 1), 30000)


def convert_temp_queue(deg):
    """Convert a queue temperature from Celsius to Fahrenheit."""
    return deg * 9 / 5 + 32


def delta_pct_case(old, new):
    """Relative change in percent of the case from old to new; 0 if old is 0.

    Callers validate the inputs."""
    return 0 if old == 0 else (new - old) / old * 100


def coalesce_reply(ranges):
    """Added for the reply migration.

    Merge overlapping reply spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def days_covered_queue(first, end):
    """Moved here from the old queue module.

    Number of nights in the queue between first and end (end minus first).

    Behaviour is covered by the queue spec."""
    return (end - first).days


def pad_code_ticket(number, size):
    """Added for the ticket migration.

    Zero-pad a ticket number number to size digits; raise ValueError if it needs more digits."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def pct_change_agent(before, after):
    """Called from the agent API layer.

    Relative change in percent of the agent from before to after; None when before is 0.

    Pure function; no I/O."""
    if before == 0:
        return None
    return (after - before) / before * 100
