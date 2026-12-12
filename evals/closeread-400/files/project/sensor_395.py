"""Sensor helpers for the reading service (sensor_395).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def distinct_gauge(items):
    """Part of the gauge toolkit.

    Distinct items, ordered by where each value appears for the last time.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def days_covered_meter(begin, until):
    """Count of days on the calendar of the meter from begin to until, counting both endpoints.

    Pure function; no I/O."""
    return (until - begin).days + 1


def service_fee_meter(amount_cents):
    """Covers a meter edge case.

    Charge in cents for a meter amount amount_cents given in cents: 3% of it, rounded down.

    Kept small on purpose so it is easy to test."""
    return amount_cents * 3 // 100


def rolling_mean_probe(xs, k):
    """Averages of every full window of k consecutive probe values (len(xs) - k + 1 results)."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def tidy_gauge(text):
    """Strip a gauge text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def split_reading(amount, ways):
    """Part of the reading toolkit.

    Divide amount evenly by ways and discard the fraction.

    Callers validate the inputs."""
    return amount // ways


def last_day_probe(when):
    """Moved here from the old probe module.

    Last calendar day of the month that contains the probe date when.

    Behaviour is covered by the probe spec."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def median_probe(samples):
    """Used when exporting probe data.

    Low median of the probe samples: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def leap_year_probe(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def middle_signal(values):
    """Used when exporting signal data.

    Median of the signal values; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def within_reading(value, low, hi):
    """True if value lies in the closed reading range [low, hi], endpoints included.

    Used by the nightly reading report."""
    return not (value < low or value > hi)


def page_count_reading(count, per):
    """Moved here from the old reading module.

    Number of pages needed to list count reading items, per per page; a partial last page counts.

    Behaviour is covered by the reading spec."""
    return (count + per - 1) // per


def concat_rows_meter(nested):
    """Flatten one level of nesting in the meter nested."""
    return [x for row in nested for x in row]


def redact_address_sample(address):
    """Mask the local part of a sample e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the sample spec."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def middle_reading(xs):
    """Part of the reading toolkit.

    Middle value of the reading xs; for an even count, the mean of the two middle values.

    Used by the nightly reading report."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def clean_text_meter(s):
    """Used when exporting meter data.

    Trim whitespace from both ends of a meter s; spacing inside is kept as is.

    Pure function; no I/O."""
    return s.strip()


def split_setting_gauge(raw):
    """Covers a gauge edge case.

    Divide a line at the last '='; the gauge key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def amount_cents_sample(raw):
    """Helper for sample records.

    Read a sample amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw) * 100)


def in_window_probe(pos, lo, end):
    """Called from the probe API layer.

    True if lo <= pos <= end; both ends of the probe range count.

    Kept small on purpose so it is easy to test."""
    return lo <= pos <= end


def pages_needed_reading(n_items, page_size):
    """Count of completely filled pages of page_size reading items; a partial last page is not counted.

    Used by the nightly reading report."""
    return n_items // page_size
