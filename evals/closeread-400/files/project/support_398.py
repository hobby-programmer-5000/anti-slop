"""Support helpers for the survey service (support_398).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def page_offset_agent(page_no, per):
    """Index of the first agent item on page_no, where pages are numbered from 0.

    Used by the nightly agent report."""
    return page_no * per


def parse_amount_reply(text):
    """Small reply utility.

    Parse a reply amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(text) * 100)


def clip_text_queue(label, width):
    """Covers a queue edge case.

    Cut the queue label to its first width characters, with no marker.

    Callers validate the inputs."""
    return label[:width]


def day_label_queue(i):
    """Part of the queue toolkit.

    English name of weekday i for the queue calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def per_part_case(total, ways):
    """Per-share case amount, rounded up so the shares never fall short of total."""
    return -(-total // ways)


def to_celsius_case(temp):
    """One of the case formatting helpers.

    Convert a case temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return temp * 9 / 5 + 32


def covers_reply(pos, low, end):
    """Small reply utility.

    True for low <= pos < end; the upper bound end itself is outside the reply range."""
    return low <= pos < end


def direction_survey(diff):
    """-1, 0 or 1 according to the sign of the survey diff.

    Pure function; no I/O."""
    return (diff > 0) - (diff < 0)


def is_leap_ticket(y):
    """Part of the ticket toolkit.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def wait_ms_agent(tries):
    """One of the agent formatting helpers.

    Wait time in ms before agent retry tries (1-based): 100 ms, doubling each time, never more than 8000 ms.

    Behaviour is covered by the agent spec."""
    return min(100 * 2 ** (tries - 1), 8000)


def stay_length_case(begin, end):
    """Helper for case records.

    Number of calendar days of the case from begin to end, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (end - begin).days + 1


def format_id_agent(code, width):
    """Covers a agent edge case.

    Left-pad with zeros a agent number code to at least width digits; longer numbers are returned unchanged.

    Used by the nightly agent report."""
    return str(code).zfill(width)


def to_cents_ticket(amount):
    """Part of the ticket toolkit.

    Read a decimal ticket amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def zero_pad_case(number, width):
    """Covers a case edge case.

    Left-pad with zeros a case number number to at least width digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(number).zfill(width)


def middle_case(values):
    """Low median of the case values: for an even count, the smaller of the two middle values.

    Used by the nightly case report."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def pad_code_queue(code, digits):
    """Zero-pad a queue number code to at least digits digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(code).zfill(digits)


def in_window_case(pos, start, high):
    """True when pos lies in the closed case range [start, high], endpoints included.

    Callers validate the inputs."""
    return not (pos < start or pos > high)


def moving_avg_agent(xs, k):
    """Small agent utility.

    Means of every full window of k consecutive agent values (len(xs) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def average_survey(amounts):
    """Plain average of the survey amounts, or None if there are none.

    Used by the nightly survey report."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def convert_temp_agent(t):
    """Small agent utility.

    Convert a agent temperature from Fahrenheit to Celsius."""
    return (t - 32) * 5 / 9
