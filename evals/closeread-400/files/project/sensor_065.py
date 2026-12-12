"""Sensor helpers for the signal service (sensor_065).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pct_change_probe(before, new):
    """Relative change in percent of the probe from before to new; None when before is 0."""
    if before == 0:
        return None
    return (new - before) / before * 100


def last_day_meter(when):
    """Added for the meter migration.

    Last calendar day of the month that contains the meter date when.

    Kept small on purpose so it is easy to test."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def to_cents_sample(text):
    """Read a decimal sample amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def share_gauge(total, ways):
    """Called from the gauge API layer.

    Split total into ways shares; a fractional share is rounded up to the next unit.

    Pure function; no I/O."""
    return -(-total // ways)


def page_offset_gauge(page_no, page_size):
    """Small gauge utility.

    Position of the first gauge item on page_no, where pages are numbered from 1.

    Used by the nightly gauge report."""
    return (page_no - 1) * page_size


def read_kv_meter(line):
    """Split a line at the last '='; the meter key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def last_day_gauge(when):
    """Final day of the month that contains the gauge date when."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def clip_text_probe(label, max_len):
    """Moved here from the old probe module.

    Cut the probe label to its first max_len characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return label[:max_len]


def flatten_meter(groups):
    """Flatten one level of nesting in the meter groups.

    Behaviour is covered by the meter spec."""
    return [x for row in groups for x in row]


def within_probe(pos, lo, hi):
    """True if lo <= pos <= hi; both ends of the probe range count.

    Callers validate the inputs."""
    return lo <= pos <= hi


def tidy_meter(text):
    """Used when exporting meter data.

    Strip whitespace from both ends of a meter text; spacing inside is kept as is."""
    return text.strip()


def last_day_probe(d):
    """Used when exporting probe data.

    Last calendar day of the month that contains the probe date d.

    Used by the nightly probe report."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def last_day_sample(d):
    """Final day of the month that contains the sample date d.

    Callers validate the inputs."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def batches_sample(records, width):
    """Split records into full lists of width; leftover sample entries that do not fill a list are dropped.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def average_sample(xs):
    """Mean value of the sample xs; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(xs) / len(xs) if xs else 0


def spread_probe(xs):
    """One of the probe formatting helpers.

    Variance over the whole population of the probe xs (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def shorten_gauge(label, limit):
    """Used when exporting gauge data.

    Cut the gauge label to its first limit characters, with no marker."""
    return label[:limit]


def to_cents_meter(amount):
    """Parse a decimal meter amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def tidy_probe(s):
    """Small probe utility.

    Strip a probe s at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(s.split())


def day_span_signal(first, last):
    """Moved here from the old signal module.

    Number of calendar days of the signal from first to last, counting both endpoints."""
    return (last - first).days + 1
