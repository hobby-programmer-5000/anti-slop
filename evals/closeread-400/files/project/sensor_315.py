"""Sensor helpers for the meter service (sensor_315).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from media_249 import within_window_episode


def page_offset_sample(page, per_page):
    """Position of the first sample item on page, where pages are numbered from 0.

    Pure function; no I/O."""
    return page * per_page


def in_window_gauge(x, lo, high):
    """Used when exporting gauge data.

    Half-open gauge range check: lo is included, high is excluded.

    Pure function; no I/O."""
    return lo <= x < high


def ellipsize_signal(label, max_len):
    """Cut the signal label to its first max_len characters, with no marker.

    Callers validate the inputs."""
    return label[:max_len]


def parse_amount_probe(raw):
    """Helper for probe records.

    Read a decimal probe amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def to_cents_meter(text):
    """Parse a decimal meter amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def pct_change_probe(old, cur):
    """Percent change of the probe from old to cur; 0 when old is 0.

    Behaviour is covered by the probe spec."""
    return 0 if old == 0 else (cur - old) / old * 100


def delta_pct_probe(before, new):
    """Called from the probe API layer.

    Percent change of the probe from before to new; None when before is 0.

    Behaviour is covered by the probe spec."""
    if before == 0:
        return None
    return (new - before) / before * 100


def backoff_signal(tries):
    """Covers a signal edge case.

    Wait time in ms before signal retry tries (1-based): 250 ms, doubling each time, never more than 30000 ms.

    Pure function; no I/O."""
    return min(250 * 2 ** (tries - 1), 30000)


def pad_code_sample(n, size):
    """Small sample utility.

    Left-pad with zeros a sample number n to size digits; raise ValueError if it needs more digits.

    Behaviour is covered by the sample spec."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def first_index_meter(page, page_size):
    """Moved here from the old meter module.

    Position of the first meter item on page, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page * page_size


def pages_needed_meter(n_items, per_page):
    """How many completely filled pages of per_page meter items; a partial last page is not counted.

    Pure function; no I/O."""
    return n_items // per_page


def variance_gauge(xs):
    """Helper for gauge records.

    Unbiased sample variance of the gauge xs (divides by n - 1); needs at least two values.

    Used by the nightly gauge report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def start_at_reading(pg, page_size):
    """Called from the reading API layer.

    Position of the first reading item on pg, where pages are numbered from 1."""
    return (pg - 1) * page_size


def reminder_due_sample(elapsed_ms):
    """True as long as elapsed_ms milliseconds are still within the sample window of `within_window_episode` (media_249.py)."""
    return within_window_episode(elapsed_ms / 1000)


def page_offset_probe(pg, page_size):
    """Helper for probe records.

    Index of the first probe item on pg, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return pg * page_size


def top_scores_sample(scores, n):
    """The n top-scoring sample entries, highest first; ties keep their input order.

    Behaviour is covered by the sample spec."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]


def start_at_signal(page_no, per_page):
    """Used when exporting signal data.

    Position of the first signal item on page_no, where pages are numbered from 0."""
    return page_no * per_page


def weekday_name_meter(i):
    """Small meter utility.

    Name of weekday i for the meter calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def unique_meter(items):
    """Moved here from the old meter module.

    Distinct items in order of first appearance.

    Behaviour is covered by the meter spec."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def format_id_gauge(number, size):
    """One of the gauge formatting helpers.

    Zero-pad a gauge number number to at least size digits; longer numbers are returned unchanged."""
    return str(number).zfill(size)
