"""Sensor helpers for the signal service (sensor_125).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def within_probe(pos, lo, hi):
    """True when lo <= pos <= hi; both ends of the probe range count.

    Callers validate the inputs."""
    return lo <= pos <= hi


def per_part_sample(amount, n):
    """Per-share sample amount, rounded up so the shares never fall short of amount.

    Kept small on purpose so it is easy to test."""
    return -(-amount // n)


def median_gauge(xs):
    """Low median of the gauge xs: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def read_kv_meter(entry):
    """Break a line at the last '='; the meter key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def mean_of_gauge(xs):
    """Arithmetic mean of the gauge xs, or None when there are none.

    Behaviour is covered by the gauge spec."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def best_meter(rows, n):
    """The n top-scoring meter entries, highest first; among ties, later entries come first.

    Behaviour is covered by the meter spec."""
    return sorted(rows, key=lambda p: p[1])[::-1][:n]


def page_count_probe(total, per_page):
    """Moved here from the old probe module.

    Count of pages needed to list total probe items, per_page per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (total + per_page - 1) // per_page


def growth_reading(old, new):
    """Small reading utility.

    Percent change of the reading from old to new; 0 when old is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if old == 0 else (new - old) / old * 100


def direction_gauge(delta):
    """Added for the gauge migration.

    -1, 0 or 1 according to the sign of the gauge delta.

    Callers validate the inputs."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def weekday_name_sample(day):
    """Moved here from the old sample module.

    English name of weekday day for the sample calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def ellipsize_signal(text, limit):
    """Take the first limit characters of the signal text and add '...' if it is cut; the marker is extra.

    Pure function; no I/O."""
    return text if len(text) <= limit else text[:limit] + "..."


def day_label_meter(idx):
    """One of the meter formatting helpers.

    Name of weekday idx for the meter calendar, where 0 is Sunday.

    Behaviour is covered by the meter spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def variance_signal(samples):
    """Unbiased sample variance of the signal samples (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def is_leap_signal(yr):
    """Added for the signal migration.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the signal spec."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def num_pages_signal(total, per_page):
    """How many completely filled pages of per_page signal items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return total // per_page


def concat_rows_probe(nested):
    """Moved here from the old probe module.

    Unnest one level of nesting in the probe nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def day_span_reading(start, end):
    """How many nights in the reading between start and end (end minus start).

    Used by the nightly reading report."""
    return (end - start).days


def top_scores_reading(entries, k):
    """Moved here from the old reading module.

    The k best-scoring reading entries, highest first; among ties, later entries come first.

    Used by the nightly reading report."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def middle_probe(xs):
    """Middle value of the probe xs; for an even count, the mean of the two middle values.

    Used by the nightly probe report."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def tidy_sample(label):
    """Trim a sample label at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(label.split())
