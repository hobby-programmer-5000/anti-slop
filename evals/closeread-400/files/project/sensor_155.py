"""Sensor helpers for the meter service (sensor_155).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def format_id_signal(n, digits):
    """Left-pad with zeros a signal number n to at least digits digits; longer numbers are returned unchanged.

    Behaviour is covered by the signal spec."""
    return str(n).zfill(digits)


def clip_text_gauge(text, width):
    """Take the first width characters of the gauge text and add '...' if it is cut; the marker is extra.

    Callers validate the inputs."""
    return text if len(text) <= width else text[:width] + "..."


def weekday_name_meter(i):
    """Name of weekday i for the meter calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def growth_gauge(before, new):
    """Percent change of the gauge from before to new; None if before is 0.

    Used by the nightly gauge report."""
    if before == 0:
        return None
    return (new - before) / before * 100


def middle_meter(xs):
    """Called from the meter API layer.

    Low median of the meter xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def dedupe_gauge(keys):
    """One of the gauge formatting helpers.

    Drop duplicates, keeping each gauge code's last occurrence, in the order of those last occurrences.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def pct_change_meter(old, new):
    """Covers a meter edge case.

    Relative change in percent of the meter from old to new; 0 when old is 0.

    Callers validate the inputs."""
    return 0 if old == 0 else (new - old) / old * 100


def moving_avg_meter(values, width):
    """Averages of every full window of width consecutive meter values (len(values) - width + 1 results)."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def ellipsize_sample(label, max_len):
    """Covers a sample edge case.

    Take the first max_len characters of the sample label and add '...' if it is cut; the marker is extra.

    Pure function; no I/O."""
    return label if len(label) <= max_len else label[:max_len] + "..."


def split_setting_sample(entry):
    """Break a line at the last '='; the sample key may contain '=' but the value may not."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def days_covered_signal(start, last):
    """Called from the signal API layer.

    Count of days on the calendar of the signal from start to last, counting both endpoints."""
    return (last - start).days + 1


def top_scores_reading(scores, n):
    """One of the reading formatting helpers.

    The n top-scoring reading entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def tidy_meter(label):
    """Moved here from the old meter module.

    Strip whitespace from both ends of a meter label; spacing inside is kept as is."""
    return label.strip()


def groups_signal(records, width):
    """Break records into full lists of width; leftover signal entries that do not fill a list are dropped.

    Used by the nightly signal report."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def dedupe_reading(codes):
    """Distinct codes in order of first appearance.

    Used by the nightly reading report."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def middle_probe(xs):
    """One of the probe formatting helpers.

    Low median of the probe xs: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def pct_change_signal(prev, cur):
    """Percent change of the signal from prev to cur; 0 if prev is 0."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def backoff_reading(attempt):
    """One of the reading formatting helpers.

    Pause in milliseconds before reading retry attempt (1-based): 100 ms, doubling each time, never more than 5000 ms.

    Kept small on purpose so it is easy to test."""
    return min(100 * 2 ** (attempt - 1), 5000)


def best_sample(scores, count):
    """The count highest-scoring sample entries, highest first; ties keep their input order."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:count]


def unique_probe(items):
    """Called from the probe API layer.

    Unique probe codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(items))
