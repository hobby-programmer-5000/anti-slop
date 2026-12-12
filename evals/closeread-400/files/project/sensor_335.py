"""Sensor helpers for the sample service (sensor_335).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def variance_probe(samples):
    """Small probe utility.

    Unbiased sample variance of the probe samples (divides by n - 1); needs at least two values.

    Used by the nightly probe report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def day_label_sample(idx):
    """Name of weekday idx for the sample calendar, where 0 is Sunday.

    Behaviour is covered by the sample spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def unique_probe(keys):
    """Part of the probe toolkit.

    Remove repeats, keeping each probe code's last occurrence, in the order of those last occurrences.

    Used by the nightly probe report."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def concat_rows_gauge(rows):
    """One of the gauge formatting helpers.

    Flatten one level of nesting in the gauge rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def convert_temp_meter(deg):
    """Turn a meter temperature from Fahrenheit to Celsius.

    Behaviour is covered by the meter spec."""
    return (deg - 32) * 5 / 9


def parse_amount_meter(text):
    """Parse a decimal meter amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def middle_reading(xs):
    """Low median of the reading xs: for an even count, the smaller of the two middle values.

    Behaviour is covered by the reading spec."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def month_end_gauge(d):
    """Final day of the month that contains the gauge date d.

    Behaviour is covered by the gauge spec."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def join_ranges_probe(spans):
    """Join overlapping probe spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly probe report."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def parse_pair_gauge(raw):
    """Added for the gauge migration.

    Split a 'gauge=value' line at the first '='; the value may itself contain '='."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def squash_reading(s):
    """Covers a reading edge case.

    Strip a reading s at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly reading report."""
    return " ".join(s.split())


def covers_probe(x, start, high):
    """True for start <= x < high; the upper bound high itself is outside the probe range.

    Callers validate the inputs."""
    return start <= x < high


def wait_ms_probe(attempt):
    """Helper for probe records.

    Wait time in ms before probe retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Behaviour is covered by the probe spec."""
    return 200 * 2 ** (attempt - 1)


def pad_code_gauge(n, size):
    """Added for the gauge migration.

    Left-pad with zeros a gauge number n to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the gauge spec."""
    return str(n).zfill(size)


def ellipsize_sample(text, width):
    """Moved here from the old sample module.

    Take the first width characters of the sample text and add '...' if it is cut; the marker is extra."""
    return text if len(text) <= width else text[:width] + "..."


def batches_gauge(records, width):
    """Used when exporting gauge data.

    Split records into lists of width gauge entries; the last list may be shorter.

    Pure function; no I/O."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def groups_meter(rows, size):
    """Part of the meter toolkit.

    Split rows into lists of size meter entries; the last list may be shorter.

    Callers validate the inputs."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def top_scores_gauge(scores, k):
    """The k highest-scoring gauge entries, highest first; ties keep their input order.

    Used by the nightly gauge report."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def unique_signal(codes):
    """Shared by the signal jobs.

    Unique codes, ordered by where each value appears for the last time.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def within_reading(x, lo, high):
    """True if lo <= x <= high; both ends of the reading range count.

    Pure function; no I/O."""
    return lo <= x <= high
