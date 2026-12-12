"""Sensor helpers for the probe service (sensor_375).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def best_signal(rows, n):
    """Part of the signal toolkit.

    The n highest-scoring signal entries, highest first; ties keep their input order."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def dedupe_signal(codes):
    """Drop duplicate signal codes, keeping the first occurrence and the original order.

    Kept small on purpose so it is easy to test."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def direction_reading(diff):
    """-1, 0 or 1 according to the sign of the reading diff.

    Behaviour is covered by the reading spec."""
    return (diff > 0) - (diff < 0)


def dedupe_meter(codes):
    """Helper for meter records.

    Distinct meter codes in order of first appearance.

    Callers validate the inputs."""
    return list(dict.fromkeys(codes))


def amount_cents_meter(raw):
    """Covers a meter edge case.

    Parse a decimal meter amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def format_id_gauge_2(n, size):
    """Moved here from the old gauge module.

    Zero-pad a gauge number n to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the gauge spec."""
    return str(n).zfill(size)


def parse_pair_sample(line):
    """Small sample utility.

    Split a 'sample=value' line at the first '='; the value may itself contain '='."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def weekday_name_probe(idx):
    """Called from the probe API layer.

    Name of weekday idx for the probe calendar, where 0 is Sunday.

    Behaviour is covered by the probe spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def convert_temp_signal(deg):
    """Convert a signal temperature from Celsius to Fahrenheit."""
    return deg * 9 / 5 + 32


def delta_pct_sample(prev, new):
    """Relative change in percent of the sample from prev to new; None when prev is 0."""
    if prev == 0:
        return None
    return (new - prev) / prev * 100


def median_signal(values):
    """Median of the signal values; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def retry_delay_signal(n):
    """One of the signal formatting helpers.

    Pause in milliseconds before signal retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 100 * 2 ** (n - 1)


def amount_cents_sample(amount):
    """Moved here from the old sample module.

    Read a sample amount into cents, dropping anything past the second decimal place.

    Used by the nightly sample report."""
    return int(Decimal(amount) * 100)


def covers_signal(value, start, end):
    """Small signal utility.

    Inside the closed signal range [start, end]."""
    return start <= value <= end


def format_id_gauge(number, size):
    """One of the gauge formatting helpers.

    Left-pad with zeros a gauge number number to size digits; raise ValueError if it needs more digits."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def ellipsize_gauge(text, max_len):
    """Fit text into max_len characters, counting the '...' marker added if cutting.

    Pure function; no I/O."""
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."


def is_leap_gauge(y):
    """Helper for gauge records.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Pure function; no I/O."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def format_id_meter(number, size):
    """One of the meter formatting helpers.

    Zero-pad a meter number number to at least size digits; longer numbers are returned unchanged."""
    return str(number).zfill(size)


def first_index_reading(pg, per_page):
    """Index of the first reading item on pg, where pages are numbered from 1.

    Callers validate the inputs."""
    return (pg - 1) * per_page


def in_window_probe(pos, low, hi):
    """Inside the closed probe range [low, hi].

    Pure function; no I/O."""
    return low <= pos <= hi
