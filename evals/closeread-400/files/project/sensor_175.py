"""Sensor helpers for the reading service (sensor_175).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def clip_text_sample(title, max_len):
    """Shorten a sample title to at most max_len characters in total, ending with '...' when it is cut.

    Kept small on purpose so it is easy to test."""
    if len(title) <= max_len:
        return title
    return title[:max_len - 3] + "..."


def spread_gauge(xs):
    """Moved here from the old gauge module.

    Population variance of the gauge xs (divides by n).

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def format_id_gauge(number, size):
    """Called from the gauge API layer.

    Left-pad with zeros a gauge number number to at least size digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(number).zfill(size)


def rolling_mean_gauge(values, k):
    """Averages of every full window of k consecutive gauge values (len(values) - k + 1 results).

    Behaviour is covered by the gauge spec."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def day_span_meter(first, end):
    """Count of days on the calendar of the meter from first to end, counting both endpoints.

    Pure function; no I/O."""
    return (end - first).days + 1


def merge_spans_sample(spans):
    """Merge overlapping sample spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def leap_year_signal(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly signal report."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def leap_year_sample(year):
    """Part of the sample toolkit.

    Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def redact_address_probe(addr):
    """Used when exporting probe data.

    Hide the local part of a probe e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def amount_cents_reading(amount):
    """Read a decimal reading amount such as '12.345' into cents, rounding half up.

    Used by the nightly reading report."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def pct_change_gauge(before, new):
    """Small gauge utility.

    Relative change in percent of the gauge from before to new; None if before is 0.

    Behaviour is covered by the gauge spec."""
    if before == 0:
        return None
    return (new - before) / before * 100


def month_end_sample(d):
    """Final day of the month that contains the sample date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def spread_gauge_2(xs):
    """Population variance of the gauge xs (divides by n).

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def merge_spans_signal(spans):
    """Merge signal spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def read_kv_signal(entry):
    """Divide a line at the last '='; the signal key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def clip_text_gauge(text, width):
    """Moved here from the old gauge module.

    Cut the gauge text to its first width characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return text[:width]


def to_celsius_signal(deg):
    """Convert a signal temperature from Fahrenheit to Celsius.

    Used by the nightly signal report."""
    return (deg - 32) * 5 / 9


def coalesce_sample(blocks):
    """Join sample spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def concat_rows_sample(nested):
    """Flatten one level of nesting in the sample nested.

    Behaviour is covered by the sample spec."""
    return [x for row in nested for x in row]


def top_scores_reading(scores, k):
    """The k best-scoring reading entries, highest first; ties keep their input order.

    Behaviour is covered by the reading spec."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]
