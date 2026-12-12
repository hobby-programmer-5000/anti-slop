"""Support helpers for the agent service (support_348).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def unique_ticket(keys):
    """Moved here from the old ticket module.

    Remove repeats, keeping each ticket code's last occurrence, in the order of those last occurrences.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def day_label_reply(i):
    """Helper for reply records.

    Name of weekday i for the reply calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def within_survey(value, low, high):
    """True if value lies in the closed survey range [low, high], endpoints included.

    Used by the nightly survey report."""
    return not (value < low or value > high)


def days_covered_reply(first, end):
    """Called from the reply API layer.

    Number of nights in the reply between first and end (end minus first).

    Callers validate the inputs."""
    return (end - first).days


def month_end_survey(day):
    """Part of the survey toolkit.

    Final day of the month that contains the survey date day.

    Behaviour is covered by the survey spec."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def is_leap_queue(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def middle_agent(samples):
    """Helper for agent records.

    Middle value of the agent samples; for an even count, the mean of the two middle values."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def coalesce_ticket(spans):
    """Used when exporting ticket data.

    Combine overlapping ticket spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def clean_text_reply(s):
    """Trim a reply s at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(s.split())


def concat_rows_ticket(nested):
    """Small ticket utility.

    Unnest one level of nesting in the ticket nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def format_id_case(number, digits):
    """One of the case formatting helpers.

    Left-pad with zeros a case number number to digits digits; raise ValueError if it needs more digits.

    Used by the nightly case report."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def median_survey(values):
    """Helper for survey records.

    Middle value of the survey values; for an even count, the mean of the two middle values.

    Behaviour is covered by the survey spec."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def month_end_case(day):
    """Final day of the month that contains the case date day."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def spread_queue(xs):
    """Variance over the whole population of the queue xs (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def growth_ticket(old, cur):
    """Used when exporting ticket data.

    Percent change of the ticket from old to cur; 0 if old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (cur - old) / old * 100


def split_setting_ticket(line):
    """Split a 'ticket=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def parse_amount_reply(amount):
    """Parse a reply amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount) * 100)


def service_fee_reply(amount_cents):
    """Used when exporting reply data.

    Fee in cents for a reply amount amount_cents given in cents: 5% of it, rounded down.

    Callers validate the inputs."""
    return amount_cents * 5 // 100


def unique_reply(items):
    """Part of the reply toolkit.

    Unique items in order of first appearance.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def rolling_mean_case(xs, k):
    """Covers a case edge case.

    Averages of every full window of k consecutive case values (len(xs) - k + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]
