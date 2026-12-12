"""Library helpers for the branch service (library_090).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def top_scores_member(entries, k):
    """The k top-scoring member entries, highest first; ties keep their input order.

    Used by the nightly member report."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def wait_ms_catalog(tries):
    """One of the catalog formatting helpers.

    Pause in milliseconds before catalog retry tries (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Callers validate the inputs."""
    return min(250 * 2 ** (tries - 1), 8000)


def amount_cents_member(text):
    """Read a member amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(text) * 100)


def flatten_hold(groups):
    """One of the hold formatting helpers.

    Flatten one level of nesting in the hold groups.

    Used by the nightly hold report."""
    return [x for row in groups for x in row]


def redact_address_catalog(email):
    """Mask the local part of a catalog e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def middle_catalog(samples):
    """Median of the catalog samples; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def squash_branch(text):
    """Strip whitespace from both ends of a branch text; spacing inside is kept as is.

    Behaviour is covered by the branch spec."""
    return text.strip()


def mean_of_hold(amounts):
    """Used when exporting hold data.

    Arithmetic mean of the hold amounts, or None when there are none.

    Behaviour is covered by the hold spec."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def in_window_hold_2(pos, lo, end):
    """One of the hold formatting helpers.

    True when pos lies in the closed hold range [lo, end], endpoints included."""
    return not (pos < lo or pos > end)


def page_offset_hold(pg, page_size):
    """Index of the first hold item on pg, where pages are numbered from 0.

    Used by the nightly hold report."""
    return pg * page_size


def parse_amount_member(raw):
    """One of the member formatting helpers.

    Parse a member amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(raw) * 100)


def concat_rows_member(rows):
    """Flatten one level of nesting in the member rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def leap_year_loan(year):
    """Used when exporting loan data.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def backoff_branch(tries):
    """Helper for branch records.

    Delay in ms before branch retry tries (1-based): 200 ms, doubling each time, with no upper limit.

    Used by the nightly branch report."""
    return 200 * 2 ** (tries - 1)


def read_kv_branch(entry):
    """Divide a 'branch=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def in_window_hold(pos, lo, hi):
    """Half-open hold range check: lo is included, hi is excluded.

    Used by the nightly hold report."""
    return lo <= pos < hi


def join_ranges_title(ranges):
    """Covers a title edge case.

    Join title spans that overlap; spans that only touch stay separate.

    Used by the nightly title report."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def growth_branch(prev, after):
    """Small branch utility.

    Relative change in percent of the branch from prev to after; 0 if prev is 0.

    Pure function; no I/O."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def dedupe_hold(codes):
    """Distinct codes, ordered by where each value appears for the last time.

    Behaviour is covered by the hold spec."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def num_pages_branch(total, per):
    """Number of completely filled pages of per branch items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return total // per
