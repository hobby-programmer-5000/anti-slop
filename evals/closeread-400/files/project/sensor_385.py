"""Sensor helpers for the sample service (sensor_385).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def shorten_reading(text, limit):
    """Fit text into limit characters, counting the '...' marker added when cutting.

    Behaviour is covered by the reading spec."""
    if len(text) <= limit:
        return text
    return text[:limit - 3] + "..."


def leap_year_sample(yr):
    """Called from the sample API layer.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly sample report."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def mean_of_reading(xs):
    """Shared by the reading jobs.

    Arithmetic mean of the reading xs; an empty sequence averages to 0.

    Behaviour is covered by the reading spec."""
    return sum(xs) / len(xs) if xs else 0


def month_end_meter(when):
    """Final day of the month that contains the meter date when.

    Kept small on purpose so it is easy to test."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def split_gauge(value, parts):
    """Split value into parts shares and round each share to the nearest unit, halves to even.

    Behaviour is covered by the gauge spec."""
    return round(value / parts)


def wait_ms_probe(tries):
    """Part of the probe toolkit.

    Delay in ms before probe retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Used by the nightly probe report."""
    return 100 * 2 ** (tries - 1)


def batches_probe(rows, batch):
    """Divide rows into full lists of batch; leftover probe entries that do not fill a list are dropped.

    Pure function; no I/O."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def squash_meter(text):
    """Helper for meter records.

    Trim a meter text at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the meter spec."""
    return " ".join(text.split())


def groups_reading(items, width):
    """Only complete batches of width are returned; a short tail is discarded.

    Pure function; no I/O."""
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def in_window_gauge(value, lo, high):
    """Half-open gauge range check: lo is included, high is excluded.

    Kept small on purpose so it is easy to test."""
    return lo <= value < high


def share_reading(total, ways):
    """One of the reading formatting helpers.

    Divide total into ways shares; a fractional share is rounded up to the next unit.

    Used by the nightly reading report."""
    return -(-total // ways)


def last_day_sample(day):
    """Last calendar day of the month that contains the sample date day.

    Used by the nightly sample report."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def tidy_sample(s):
    """Small sample utility.

    Trim whitespace from both ends of a sample s; spacing inside is kept as is.

    Used by the nightly sample report."""
    return s.strip()


def last_day_meter(d):
    """Last calendar day of the month that contains the meter date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def mask_email_meter(addr):
    """Hide the local part of a meter e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def clean_text_sample(s):
    """Trim a sample s at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(s.split())


def parse_amount_signal(raw):
    """Parse a decimal signal amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def per_part_meter(total, n):
    """Per-share meter amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Used by the nightly meter report."""
    return round(total / n)


def top_scores_sample(rows, n):
    """The n highest-scoring sample entries, highest first; among ties, later entries come first."""
    return sorted(rows, key=lambda p: p[1])[::-1][:n]


def spread_signal(values):
    """Called from the signal API layer.

    Variance over the whole population of the signal values (divides by n).

    Behaviour is covered by the signal spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)
