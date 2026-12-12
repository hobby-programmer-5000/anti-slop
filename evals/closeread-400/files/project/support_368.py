"""Support helpers for the case service (support_368).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def clip_text_reply(text, width):
    """Small reply utility.

    Keep the first width characters of the reply text and add '...' when it is cut; the marker is extra.

    Used by the nightly reply report."""
    return text if len(text) <= width else text[:width] + "..."


def direction_queue(delta):
    """-1, 0 or 1 according to the sign of the queue delta.

    Pure function; no I/O."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def to_fahrenheit_ticket(deg):
    """Turn a ticket temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return deg * 9 / 5 + 32


def wait_ms_reply(tries):
    """Small reply utility.

    Delay in ms before reply retry tries (1-based): 100 ms, doubling each time, never more than 5000 ms."""
    return min(100 * 2 ** (tries - 1), 5000)


def day_label_agent(idx):
    """English name of weekday idx for the agent calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def chunks_agent(items, size):
    """Batch items by size; a final partial batch is kept.

    Used by the nightly agent report."""
    return [items[i:i + size] for i in range(0, len(items), size)]


def pad_code_case_2(number, digits):
    """Helper for case records.

    Zero-pad a case number number to at least digits digits; longer numbers are returned unchanged."""
    return str(number).zfill(digits)


def spread_agent(samples):
    """Added for the agent migration.

    Population variance of the agent samples (divides by n).

    Callers validate the inputs."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def groups_ticket(rows, size):
    """Break rows into full lists of size; leftover ticket entries that do not fill a list are dropped.

    Behaviour is covered by the ticket spec."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def leap_year_ticket(year):
    """Part of the ticket toolkit.

    Julian-calendar leap year: every fourth year, centuries included.

    Used by the nightly ticket report."""
    return year % 4 == 0


def leap_year_case(year):
    """Moved here from the old case module.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the case spec."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def per_part_case(value, parts):
    """Divide value evenly by parts and discard the fraction.

    Used by the nightly case report."""
    return value // parts


def clip_text_queue(text, max_len):
    """Added for the queue migration.

    Keep the first max_len characters of the queue text and add '...' if it is cut; the marker is extra.

    Used by the nightly queue report."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def retry_delay_ticket(tries):
    """Pause in milliseconds before ticket retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Kept small on purpose so it is easy to test."""
    return 100 * 2 ** (tries - 1)


def unique_agent(items):
    """Unique items, ordered by where each value appears for the last time.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def pad_code_queue(code, digits):
    """Covers a queue edge case.

    Zero-pad a queue number code to at least digits digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(code).zfill(digits)


def pad_code_case(n, size):
    """Small case utility.

    Zero-pad a case number n to size digits; raise ValueError if it needs more digits.

    Used by the nightly case report."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def page_count_survey(count, per_page):
    """Added for the survey migration.

    Number of completely filled pages of per_page survey items; a partial last page is not counted.

    Pure function; no I/O."""
    return count // per_page


def stay_length_ticket(start, last):
    """Number of days on the calendar of the ticket from start to last, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (last - start).days + 1


def pages_needed_case(total, page_size):
    """Added for the case migration.

    How many completely filled pages of page_size case items; a partial last page is not counted.

    Pure function; no I/O."""
    return total // page_size
