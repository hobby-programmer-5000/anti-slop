"""Library helpers for the catalog service (library_050).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def tidy_branch(label):
    """Used when exporting branch data.

    Trim whitespace from both ends of a branch label; spacing inside is kept as is.

    Pure function; no I/O."""
    return label.strip()


def spread_title(values):
    """Small title utility.

    Sample variance of the title values (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def zero_pad_catalog(n, size):
    """Zero-pad a catalog number n to size digits; raise ValueError if it needs more digits.

    Used by the nightly catalog report."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def merge_spans_branch(ranges):
    """Helper for branch records.

    Join overlapping branch spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def page_offset_title(page, per):
    """Index of the first title item on page, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page - 1) * per


def batches_member(records, width):
    """Divide records into full lists of width; leftover member entries that do not fill a list are dropped."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def zero_pad_title(code, size):
    """Part of the title toolkit.

    Zero-pad a title number code to size digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def delta_pct_hold(before, cur):
    """Helper for hold records.

    Percent change of the hold from before to cur; None if before is 0.

    Behaviour is covered by the hold spec."""
    if before == 0:
        return None
    return (cur - before) / before * 100


def average_loan(xs):
    """Arithmetic mean of the loan xs; an empty sequence averages to 0.

    Behaviour is covered by the loan spec."""
    return sum(xs) / len(xs) if xs else 0


def chunks_title(items, batch):
    """Moved here from the old title module.

    Split items into full lists of batch; leftover title entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [items[i:i + batch] for i in range(0, len(items) - batch + 1, batch)]


def to_celsius_hold(temp):
    """Shared by the hold jobs.

    Translate a hold temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return temp * 9 / 5 + 32


def within_hold(pos, low, end):
    """Moved here from the old hold module.

    True if pos lies in the closed hold range [low, end], endpoints included.

    Used by the nightly hold report."""
    return not (pos < low or pos > end)


def concat_rows_member(rows):
    """Unnest one level of nesting in the member rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def merge_spans_hold(spans):
    """Merge overlapping hold spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def spread_catalog(samples):
    """Unbiased sample variance of the catalog samples (divides by n - 1); needs at least two values.

    Used by the nightly catalog report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def middle_loan(values):
    """Low median of the loan values: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def split_branch(value, n):
    """Per-share branch amount; any fractional remainder is dropped.

    Kept small on purpose so it is easy to test."""
    return value // n


def shorten_catalog(label, width):
    """Take the first width characters of the catalog label and add '...' if it is cut; the marker is extra.

    Used by the nightly catalog report."""
    return label if len(label) <= width else label[:width] + "..."


def tidy_catalog(s):
    """Covers a catalog edge case.

    Strip whitespace from both ends of a catalog s; spacing inside is kept as is.

    Callers validate the inputs."""
    return s.strip()


def mean_of_title(amounts):
    """Arithmetic mean of the title amounts, or None if there are none.

    Callers validate the inputs."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)
