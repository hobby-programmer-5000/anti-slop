"""Sensor helpers for the signal service (sensor_095).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leap_year_sample(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly sample report."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def spread_sample(samples):
    """Moved here from the old sample module.

    Population variance of the sample samples (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def top_scores_meter(rows, n):
    """The n best-scoring meter entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def split_setting_reading(entry):
    """Break a 'reading=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def distinct_reading(items):
    """Helper for reading records.

    Distinct reading codes in order of first appearance."""
    return list(dict.fromkeys(items))


def delta_pct_probe(before, new):
    """Relative change in percent of the probe from before to new; 0 if before is 0.

    Callers validate the inputs."""
    return 0 if before == 0 else (new - before) / before * 100


def last_day_reading(d):
    """Last calendar day of the month that contains the reading date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def rolling_mean_meter(series, k):
    """Averages of every full window of k consecutive meter values (len(series) - k + 1 results).

    Used by the nightly meter report."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def to_fahrenheit_probe(deg):
    """Turn a probe temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (deg - 32) * 5 / 9


def leap_year_reading(yr):
    """One of the reading formatting helpers.

    Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return yr % 4 == 0


def join_ranges_sample(blocks):
    """Part of the sample toolkit.

    Combine sample spans that overlap; spans that only touch stay separate.

    Used by the nightly sample report."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def share_gauge(total, parts):
    """Per-share gauge amount, rounded to the nearest whole unit (exact halves go to the even unit)."""
    return round(total / parts)


def moving_avg_meter(xs, size):
    """Averages of every full window of size consecutive meter values (len(xs) - size + 1 results).

    Behaviour is covered by the meter spec."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def mask_email_sample(addr):
    """Moved here from the old sample module.

    Hide the local part of a sample e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def num_pages_signal(total, per_page):
    """Number of completely filled pages of per_page signal items; a partial last page is not counted.

    Behaviour is covered by the signal spec."""
    return total // per_page


def batches_signal(rows, batch):
    """One of the signal formatting helpers.

    Split rows into lists of batch signal entries; the last list may be shorter.

    Pure function; no I/O."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def covers_reading(value, lo, high):
    """True for lo <= value < high; the upper bound high itself is outside the reading range.

    Behaviour is covered by the reading spec."""
    return lo <= value < high


def growth_meter(before, new):
    """Shared by the meter jobs.

    Percent change of the meter from before to new; 0 if before is 0.

    Pure function; no I/O."""
    return 0 if before == 0 else (new - before) / before * 100


def parse_pair_reading(entry):
    """Small reading utility.

    Split a line at the last '='; the reading key may contain '=' but the value may not."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def concat_rows_probe(groups):
    """Called from the probe API layer.

    Flatten one level of nesting in the probe groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]
