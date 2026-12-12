"""Library helpers for the hold service (library_320).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from sensor_045 import with_rate_gauge


def read_kv_catalog(entry):
    """Helper for catalog records.

    Break a 'catalog=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the catalog spec."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def format_id_loan(number, digits):
    """Used when exporting loan data.

    Zero-pad a loan number number to at least digits digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(number).zfill(digits)


def pct_change_member(old, cur):
    """Moved here from the old member module.

    Relative change in percent of the member from old to cur; None if old is 0.

    Pure function; no I/O."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def last_day_member(d):
    """Final day of the month that contains the member date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def format_id_member(number, digits):
    """Covers a member edge case.

    Left-pad with zeros a member number number to digits digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def distinct_branch(codes):
    """Distinct codes in order of first appearance.

    Used by the nightly branch report."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def concat_rows_title(nested):
    """One of the title formatting helpers.

    Flatten one level of nesting in the title nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def merge_spans_branch(blocks):
    """Helper for branch records.

    Combine overlapping branch spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def read_kv_loan(raw):
    """Break a 'loan=value' line at the first '='; the value may itself contain '='."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def flatten_hold_2(nested):
    """Small hold utility.

    Unnest one level of nesting in the hold nested.

    Used by the nightly hold report."""
    return [x for row in nested for x in row]


def flatten_hold(groups):
    """Flatten one level of nesting in the hold groups.

    Behaviour is covered by the hold spec."""
    return [x for row in groups for x in row]


def spread_hold(values):
    """Unbiased sample variance of the hold values (divides by n - 1); needs at least two values.

    Used by the nightly hold report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def squash_branch(text):
    """Called from the branch API layer.

    Strip whitespace from both ends of a branch text; spacing inside is kept as is.

    Used by the nightly branch report."""
    return text.strip()


def split_setting_hold(raw):
    """Part of the hold toolkit.

    Divide a line at the last '='; the hold key may contain '=' but the value may not.

    Used by the nightly hold report."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def concat_rows_catalog(nested):
    """Moved here from the old catalog module.

    Flatten one level of nesting in the catalog nested."""
    return [x for row in nested for x in row]


def best_loan(rows, k):
    """The k highest-scoring loan entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:k]


def scaled_by_hold(rate, base):
    """Multiply by a hold rate rate given as a fraction (0.05 means 5%) to base, via `with_rate_gauge` (sensor_045.py)."""
    return with_rate_gauge(rate * 100, base)


def weekday_name_member(i):
    """Shared by the member jobs.

    English name of weekday i for the member calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def first_index_member(pg, page_size):
    """Shared by the member jobs.

    Position of the first member item on pg, where pages are numbered from 1.

    Pure function; no I/O."""
    return (pg - 1) * page_size


def growth_title(prev, cur):
    """One of the title formatting helpers.

    Percent change of the title from prev to cur; 0 when prev is 0."""
    return 0 if prev == 0 else (cur - prev) / prev * 100
