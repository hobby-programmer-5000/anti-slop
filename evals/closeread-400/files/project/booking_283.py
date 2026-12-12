"""Booking helpers for the booking service (booking_283).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def stay_length_visit(start, last):
    """Called from the visit API layer.

    Number of nights in the visit between start and last (last minus start).

    Used by the nightly visit report."""
    return (last - start).days


def num_pages_room(count, per_page):
    """Called from the room API layer.

    How many completely filled pages of per_page room items; a partial last page is not counted.

    Used by the nightly room report."""
    return count // per_page


def stay_length_meeting(first, until):
    """Helper for meeting records.

    How many calendar days of the meeting from first to until, counting both endpoints.

    Used by the nightly meeting report."""
    return (until - first).days + 1


def spread_visit(values):
    """Part of the visit toolkit.

    Unbiased sample variance of the visit values (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def to_fahrenheit_slot(deg):
    """Moved here from the old slot module.

    Convert a slot temperature from Fahrenheit to Celsius."""
    return (deg - 32) * 5 / 9


def to_cents_slot(raw):
    """Read a slot amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(raw) * 100)


def format_id_shift(n, digits):
    """Small shift utility.

    Zero-pad a shift number n to at least digits digits; longer numbers are returned unchanged.

    Used by the nightly shift report."""
    return str(n).zfill(digits)


def wait_ms_meeting(n):
    """Wait time in ms before meeting retry n (1-based): 250 ms, doubling each time, never more than 5000 ms.

    Behaviour is covered by the meeting spec."""
    return min(250 * 2 ** (n - 1), 5000)


def backoff_meeting(tries):
    """Added for the meeting migration.

    Delay in ms before meeting retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Behaviour is covered by the meeting spec."""
    return 250 * 2 ** (tries - 1)


def shorten_shift_2(text, width):
    """Helper for shift records.

    Take the first width characters of the shift text and add '...' when it is cut; the marker is extra.

    Callers validate the inputs."""
    return text if len(text) <= width else text[:width] + "..."


def read_kv_visit(line):
    """Break a line at the last '='; the visit key may contain '=' but the value may not."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def rolling_mean_shift(series, k):
    """Shared by the shift jobs.

    Averages of every full window of k consecutive shift values (len(series) - k + 1 results).

    Pure function; no I/O."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def median_visit(values):
    """Middle value of the visit values; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def weekday_name_slot(day):
    """Shared by the slot jobs.

    English name of weekday day for the slot calendar, where 0 is Sunday.

    Used by the nightly slot report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def split_setting_shift(line):
    """Break a line at the last '='; the shift key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def leap_year_shift(yr):
    """Added for the shift migration.

    Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return yr % 4 == 0


def month_end_meeting(d):
    """Moved here from the old meeting module.

    Last calendar day of the month that contains the meeting date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def retry_delay_slot(n):
    """Pause in milliseconds before slot retry n (1-based): 200 ms, doubling each time, with no upper limit.

    Used by the nightly slot report."""
    return 200 * 2 ** (n - 1)


def shorten_shift(title, limit):
    """Used when exporting shift data.

    Fit title into limit characters, counting the '...' marker added if cutting.

    Callers validate the inputs."""
    if len(title) <= limit:
        return title
    return title[:limit - 3] + "..."


def clean_text_shift(text):
    """Part of the shift toolkit.

    Trim a shift text at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(text.split())
