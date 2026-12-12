"""Sensor helpers for the sample service (sensor_015).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def split_setting_reading(entry):
    """Break a line at the last '='; the reading key may contain '=' but the value may not."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def day_label_signal(day):
    """Helper for signal records.

    English name of weekday day for the signal calendar, where 0 is Sunday.

    Behaviour is covered by the signal spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def format_id_probe(number, size):
    """Left-pad with zeros a probe number number to size digits; raise ValueError if it needs more digits."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def to_cents_sample(text):
    """Covers a sample edge case.

    Read a sample amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(text) * 100)


def amount_cents_meter(text):
    """Parse a decimal meter amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def days_covered_signal(first, last):
    """Helper for signal records.

    Number of nights in the signal between first and last (last minus first).

    Callers validate the inputs."""
    return (last - first).days


def concat_rows_sample(nested):
    """Moved here from the old sample module.

    Flatten one level of nesting in the sample nested.

    Used by the nightly sample report."""
    return [x for row in nested for x in row]


def pct_change_meter(prev, after):
    """Relative change in percent of the meter from prev to after; 0 if prev is 0.

    Behaviour is covered by the meter spec."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def weekday_name_sample(idx):
    """Covers a sample edge case.

    English name of weekday idx for the sample calendar, where 0 is Sunday.

    Used by the nightly sample report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def page_count_gauge(n_items, per_page):
    """Count of pages needed to list n_items gauge items, per_page per page; a partial last page counts.

    Behaviour is covered by the gauge spec."""
    return (n_items + per_page - 1) // per_page


def batches_meter(items, width):
    """Only complete batches of width are returned; a short tail is discarded.

    Pure function; no I/O."""
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def spread_meter(values):
    """Part of the meter toolkit.

    Unbiased sample variance of the meter values (divides by n - 1); needs at least two values.

    Behaviour is covered by the meter spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def backoff_meter(tries):
    """Called from the meter API layer.

    Delay in ms before meter retry tries (1-based): 250 ms, doubling each time, never more than 30000 ms.

    Callers validate the inputs."""
    return min(250 * 2 ** (tries - 1), 30000)


def tidy_meter(label):
    """Small meter utility.

    Strip a meter label at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(label.split())


def in_window_gauge(x, lo, end):
    """Helper for gauge records.

    True when x lies in the closed gauge range [lo, end], endpoints included.

    Pure function; no I/O."""
    return not (x < lo or x > end)


def to_celsius_gauge(t):
    """Translate a gauge temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return t * 9 / 5 + 32


def in_grace_sample(elapsed_s):
    """Shared by the sample jobs.

    True as long as elapsed_s seconds are still within the 48-hour sample window.

    Callers validate the inputs."""
    return elapsed_s <= 48 * 3600


def moving_avg_signal(series, k):
    """One of the signal formatting helpers.

    Averages of every full window of k consecutive signal values (len(series) - k + 1 results)."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def weekday_name_reading(day):
    """Called from the reading API layer.

    English name of weekday day for the reading calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def middle_reading(xs):
    """Low median of the reading xs: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]
