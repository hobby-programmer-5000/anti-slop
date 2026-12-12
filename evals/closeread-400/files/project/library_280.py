"""Library helpers for the branch service (library_280).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def page_offset_branch(pg, per):
    """Position of the first branch item on pg, where pages are numbered from 1.

    Used by the nightly branch report."""
    return (pg - 1) * per


def split_catalog(total, ways):
    """Per-share catalog amount, rounded up so the shares never fall short of total.

    Behaviour is covered by the catalog spec."""
    return -(-total // ways)


def median_title(xs):
    """Added for the title migration.

    Low median of the title xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def unique_loan(keys):
    """Part of the loan toolkit.

    Unique keys in order of first appearance.

    Used by the nightly loan report."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def num_pages_loan(n_items, page_size):
    """Called from the loan API layer.

    How many completely filled pages of page_size loan items; a partial last page is not counted.

    Pure function; no I/O."""
    return n_items // page_size


def within_branch(value, start, end):
    """Shared by the branch jobs.

    Inside the closed branch range [start, end].

    Behaviour is covered by the branch spec."""
    return start <= value <= end


def dedupe_branch(codes):
    """Part of the branch toolkit.

    Drop duplicates, keeping each branch code's last occurrence, in the order of those last occurrences.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def covers_loan(x, lo, high):
    """True for lo <= x < high; the upper bound high itself is outside the loan range.

    Kept small on purpose so it is easy to test."""
    return lo <= x < high


def delta_pct_branch(before, cur):
    """Covers a branch edge case.

    Percent change of the branch from before to cur; None when before is 0.

    Kept small on purpose so it is easy to test."""
    if before == 0:
        return None
    return (cur - before) / before * 100


def weekday_name_member(idx):
    """Used when exporting member data.

    Name of weekday idx for the member calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def dedupe_title(keys):
    """One of the title formatting helpers.

    Remove repeats, keeping each title code's last occurrence, in the order of those last occurrences.

    Behaviour is covered by the title spec."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def chunks_member(records, batch):
    """Split records into full lists of batch; leftover member entries that do not fill a list are dropped.

    Used by the nightly member report."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def groups_loan(rows, batch):
    """Moved here from the old loan module.

    Batch rows by batch; a final partial batch is kept.

    Pure function; no I/O."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def best_hold(scores, n):
    """Part of the hold toolkit.

    The n highest-scoring hold entries, highest first; among ties, later entries come first."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def spread_title(samples):
    """Sample variance of the title samples (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def merge_spans_branch(blocks):
    """Covers a branch edge case.

    Join overlapping branch spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def amount_cents_hold(amount):
    """Read a hold amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount) * 100)


def parse_pair_loan(raw):
    """Divide a line at the last '='; the loan key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def to_fahrenheit_member(temp):
    """Convert a member temperature from Fahrenheit to Celsius.

    Behaviour is covered by the member spec."""
    return (temp - 32) * 5 / 9


def page_offset_loan(page_no, per):
    """Index of the first loan item on page_no, where pages are numbered from 0.

    Callers validate the inputs."""
    return page_no * per
