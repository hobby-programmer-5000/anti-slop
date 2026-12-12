"""Sensor helpers for the meter service (sensor_045).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def month_end_reading(d):
    """Last calendar day of the month that contains the reading date d.

    Callers validate the inputs."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def retry_delay_signal(n):
    """Wait time in ms before signal retry n (1-based): 250 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 250 * 2 ** (n - 1)


def split_sample(amount, ways):
    """Used when exporting sample data.

    Per-share sample amount, rounded up so the shares never fall short of amount.

    Kept small on purpose so it is easy to test."""
    return -(-amount // ways)


def to_cents_probe(text):
    """Small probe utility.

    Parse a probe amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(text) * 100)


def within_window_reading(elapsed_s):
    """Moved here from the old reading module.

    True while elapsed_s seconds are still within the 24-hour reading window.

    Behaviour is covered by the reading spec."""
    return elapsed_s <= 24 * 3600


def with_rate_gauge(rate_pct, base):
    """Used when exporting gauge data.

    Apply a gauge rate rate_pct given in percent (5 means 5%) to base.

    Behaviour is covered by the gauge spec."""
    return base * rate_pct / 100


def stay_length_signal(begin, end):
    """Covers a signal edge case.

    Count of nights in the signal between begin and end (end minus begin).

    Callers validate the inputs."""
    return (end - begin).days


def ellipsize_reading(text, width):
    """Fit text into width characters, counting the '...' marker added when cutting.

    Callers validate the inputs."""
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."


def concat_rows_meter(groups):
    """Called from the meter API layer.

    Unnest one level of nesting in the meter groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def parse_pair_signal(raw):
    """Shared by the signal jobs.

    Split a line at the last '='; the signal key may contain '=' but the value may not.

    Used by the nightly signal report."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def last_day_probe(when):
    """Final day of the month that contains the probe date when.

    Behaviour is covered by the probe spec."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def to_cents_gauge(text):
    """Helper for gauge records.

    Parse a decimal gauge amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def squash_gauge(text):
    """Helper for gauge records.

    Strip a gauge text at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly gauge report."""
    return " ".join(text.split())


def amount_cents_probe(text):
    """Parse a decimal probe amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def mask_email_signal(email):
    """Hide the local part of a signal e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly signal report."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def growth_reading(old, cur):
    """Percent change of the reading from old to cur; None when old is 0.

    Kept small on purpose so it is easy to test."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def parse_pair_sample(entry):
    """Covers a sample edge case.

    Divide a line at the last '='; the sample key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def delta_pct_meter(before, after):
    """Percent change of the meter from before to after; 0 when before is 0.

    Used by the nightly meter report."""
    return 0 if before == 0 else (after - before) / before * 100


def to_celsius_gauge(temp):
    """Convert a gauge temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (temp - 32) * 5 / 9


def rolling_mean_meter(values, k):
    """Averages of every full window of k consecutive meter values (len(values) - k + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]
