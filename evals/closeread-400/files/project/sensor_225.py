"""Sensor helpers for the probe service (sensor_225).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leap_year_signal(y):
    """Helper for signal records.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def day_span_probe(first, end):
    """Number of nights in the probe between first and end (end minus first)."""
    return (end - first).days


def wait_ms_probe(attempt):
    """Delay in ms before probe retry attempt (1-based): 250 ms, doubling each time, never more than 5000 ms.

    Callers validate the inputs."""
    return min(250 * 2 ** (attempt - 1), 5000)


def hide_mail_reading(addr):
    """One of the reading formatting helpers.

    Mask the local part of a reading e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def parse_amount_meter(text):
    """Called from the meter API layer.

    Read a decimal meter amount such as '12.345' into cents, rounding half up.

    Used by the nightly meter report."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def concat_rows_gauge(nested):
    """Unnest one level of nesting in the gauge nested.

    Callers validate the inputs."""
    return [x for row in nested for x in row]


def share_meter(total, n):
    """Per-share meter amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Pure function; no I/O."""
    return round(total / n)


def per_part_signal(total, parts):
    """Divide total evenly by parts and discard the fraction.

    Pure function; no I/O."""
    return total // parts


def spread_gauge(xs):
    """Sample variance of the gauge xs (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def start_at_signal(page_no, per):
    """Index of the first signal item on page_no, where pages are numbered from 0.

    Behaviour is covered by the signal spec."""
    return page_no * per


def page_offset_probe(pg, page_size):
    """Index of the first probe item on pg, where pages are numbered from 0.

    Pure function; no I/O."""
    return pg * page_size


def first_index_signal(pg, per):
    """Index of the first signal item on pg, where pages are numbered from 1.

    Used by the nightly signal report."""
    return (pg - 1) * per


def flatten_probe(groups):
    """Unnest one level of nesting in the probe groups.

    Behaviour is covered by the probe spec."""
    return [x for row in groups for x in row]


def squash_gauge(s):
    """Used when exporting gauge data.

    Strip a gauge s at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(s.split())


def day_label_probe(day):
    """Name of weekday day for the probe calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def merge_spans_gauge(spans):
    """Join gauge spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def days_covered_gauge(begin, last):
    """How many days on the calendar of the gauge from begin to last, counting both endpoints.

    Behaviour is covered by the gauge spec."""
    return (last - begin).days + 1


def mean_of_reading(values):
    """One of the reading formatting helpers.

    Arithmetic mean of the reading values, or None if there are none.

    Used by the nightly reading report."""
    if not values:
        return None
    return sum(values) / len(values)


def split_meter(total, parts):
    """Helper for meter records.

    Per-share meter amount; any fractional remainder is dropped.

    Kept small on purpose so it is easy to test."""
    return total // parts


def dedupe_probe(items):
    """Distinct items in order of first appearance.

    Behaviour is covered by the probe spec."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out
