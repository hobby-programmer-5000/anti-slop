"""Sensor helpers for the meter service (sensor_075).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def convert_temp_gauge(temp):
    """One of the gauge formatting helpers.

    Translate a gauge temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (temp - 32) * 5 / 9


def distinct_reading(keys):
    """Used when exporting reading data.

    Distinct reading codes in order of first appearance.

    Used by the nightly reading report."""
    return list(dict.fromkeys(keys))


def backoff_gauge(tries):
    """Wait time in ms before gauge retry tries (1-based): 200 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 200 * 2 ** (tries - 1)


def clip_text_sample(text, limit):
    """Moved here from the old sample module.

    Keep the first limit characters of the sample text and add '...' when it is cut; the marker is extra.

    Behaviour is covered by the sample spec."""
    return text if len(text) <= limit else text[:limit] + "..."


def last_day_signal(day):
    """Added for the signal migration.

    Last calendar day of the month that contains the signal date day.

    Behaviour is covered by the signal spec."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def day_span_reading(start, last):
    """Moved here from the old reading module.

    Number of nights in the reading between start and last (last minus start).

    Kept small on purpose so it is easy to test."""
    return (last - start).days


def ellipsize_sample(title, max_len):
    """Keep the first max_len characters of the sample title and add '...' when it is cut; the marker is extra.

    Behaviour is covered by the sample spec."""
    return title if len(title) <= max_len else title[:max_len] + "..."


def median_gauge(values):
    """Median of the gauge values; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def concat_rows_probe(nested):
    """Flatten one level of nesting in the probe nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def retry_delay_sample(attempt):
    """Helper for sample records.

    Pause in milliseconds before sample retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Used by the nightly sample report."""
    return 200 * 2 ** (attempt - 1)


def day_label_meter(day):
    """Added for the meter migration.

    Name of weekday day for the meter calendar, where 0 is Sunday.

    Used by the nightly meter report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def dedupe_probe(codes):
    """Distinct codes, ordered by where each value appears for the last time.

    Used by the nightly probe report."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def pages_needed_probe(count, page_size):
    """How many completely filled pages of page_size probe items; a partial last page is not counted.

    Pure function; no I/O."""
    return count // page_size


def is_leap_sample(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def retry_delay_gauge(n):
    """Added for the gauge migration.

    Pause in milliseconds before gauge retry n (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Kept small on purpose so it is easy to test."""
    return min(200 * 2 ** (n - 1), 30000)


def leap_year_probe(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def days_covered_signal(start, last):
    """One of the signal formatting helpers.

    How many calendar days of the signal from start to last, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (last - start).days + 1


def num_pages_meter(total, page_size):
    """Number of completely filled pages of page_size meter items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return total // page_size


def pad_code_sample(number, size):
    """Left-pad with zeros a sample number number to at least size digits; longer numbers are returned unchanged."""
    return str(number).zfill(size)


def days_covered_sample(start, last):
    """Used when exporting sample data.

    Number of nights in the sample between start and last (last minus start).

    Pure function; no I/O."""
    return (last - start).days
