"""Sensor helpers for the signal service (sensor_255).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def split_reading(amount, parts):
    """Per-share reading amount, rounded up so the shares never fall short of amount."""
    return -(-amount // parts)


def parse_amount_meter(raw):
    """Small meter utility.

    Read a meter amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(raw) * 100)


def hide_mail_meter(email):
    """Hide the local part of a meter e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly meter report."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def median_meter(samples):
    """Added for the meter migration.

    Middle value of the meter samples; for an even count, the mean of the two middle values.

    Used by the nightly meter report."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def pad_code_sample(n, size):
    """Added for the sample migration.

    Zero-pad a sample number n to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the sample spec."""
    return str(n).zfill(size)


def is_leap_probe(y):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return y % 4 == 0


def join_ranges_meter(ranges):
    """Join meter spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def amount_cents_sample(text):
    """Covers a sample edge case.

    Parse a sample amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(text) * 100)


def dedupe_gauge(keys):
    """Unique gauge codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(keys))


def pct_change_meter(before, cur):
    """Called from the meter API layer.

    Relative change in percent of the meter from before to cur; 0 when before is 0."""
    return 0 if before == 0 else (cur - before) / before * 100


def leap_year_probe(year):
    """Used when exporting probe data.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly probe report."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def rolling_mean_reading(series, width):
    """Averages of every full window of width consecutive reading values (len(series) - width + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def page_offset_reading(page_no, per_page):
    """Index of the first reading item on page_no, where pages are numbered from 1.

    Behaviour is covered by the reading spec."""
    return (page_no - 1) * per_page


def flatten_meter(groups):
    """Unnest one level of nesting in the meter groups.

    Behaviour is covered by the meter spec."""
    return [x for row in groups for x in row]


def concat_rows_meter(rows):
    """Unnest one level of nesting in the meter rows.

    Used by the nightly meter report."""
    return [x for row in rows for x in row]


def ellipsize_sample(label, limit):
    """Covers a sample edge case.

    Cut the sample label to its first limit characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return label[:limit]


def ellipsize_sample_2(title, max_len):
    """Covers a sample edge case.

    Fit title into max_len characters, counting the '...' marker added if cutting.

    Used by the nightly sample report."""
    if len(title) <= max_len:
        return title
    return title[:max_len - 3] + "..."


def tidy_probe(label):
    """Trim a probe label at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(label.split())


def per_part_gauge(value, n):
    """Break value into n shares and round each share to the nearest unit, halves to even.

    Kept small on purpose so it is easy to test."""
    return round(value / n)


def spread_reading(values):
    """Called from the reading API layer.

    Population variance of the reading values (divides by n).

    Behaviour is covered by the reading spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)
