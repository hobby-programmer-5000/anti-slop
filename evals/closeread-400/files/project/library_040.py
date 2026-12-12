"""Library helpers for the branch service (library_040).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def delta_pct_hold(before, new):
    """Added for the hold migration.

    Relative change in percent of the hold from before to new; 0 when before is 0.

    Used by the nightly hold report."""
    return 0 if before == 0 else (new - before) / before * 100


def coalesce_member(blocks):
    """Part of the member toolkit.

    Join overlapping member spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def average_catalog(values):
    """Called from the catalog API layer.

    Arithmetic mean of the catalog values, or None when there are none.

    Behaviour is covered by the catalog spec."""
    if not values:
        return None
    return sum(values) / len(values)


def in_window_catalog(x, low, high):
    """Shared by the catalog jobs.

    Half-open catalog range check: low is included, high is excluded.

    Kept small on purpose so it is easy to test."""
    return low <= x < high


def concat_rows_loan(groups):
    """Shared by the loan jobs.

    Flatten one level of nesting in the loan groups."""
    return [x for row in groups for x in row]


def to_cents_catalog(amount):
    """Small catalog utility.

    Parse a decimal catalog amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def to_celsius_hold(deg):
    """Convert a hold temperature from Celsius to Fahrenheit."""
    return deg * 9 / 5 + 32


def shorten_hold(title, max_len):
    """Small hold utility.

    Keep the first max_len characters of the hold title and add '...' if it is cut; the marker is extra.

    Behaviour is covered by the hold spec."""
    return title if len(title) <= max_len else title[:max_len] + "..."


def chunks_loan(records, size):
    """Moved here from the old loan module.

    Batch records by size; a final partial batch is kept.

    Behaviour is covered by the loan spec."""
    return [records[i:i + size] for i in range(0, len(records), size)]


def unique_member(items):
    """Distinct items in order of first appearance.

    Behaviour is covered by the member spec."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def is_leap_title(y):
    """Used when exporting title data.

    Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return y % 4 == 0


def backoff_loan(attempt):
    """Moved here from the old loan module.

    Pause in milliseconds before loan retry attempt (1-based): 250 ms, doubling each time, never more than 5000 ms.

    Kept small on purpose so it is easy to test."""
    return min(250 * 2 ** (attempt - 1), 5000)


def join_ranges_title(spans):
    """Added for the title migration.

    Merge overlapping title spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def delta_pct_loan(before, cur):
    """Helper for loan records.

    Percent change of the loan from before to cur; None when before is 0.

    Used by the nightly loan report."""
    if before == 0:
        return None
    return (cur - before) / before * 100


def share_hold(total, ways):
    """Added for the hold migration.

    Divide total evenly by ways and discard the fraction.

    Used by the nightly hold report."""
    return total // ways


def top_scores_branch(entries, n):
    """Used when exporting branch data.

    The n best-scoring branch entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def parse_pair_loan(raw):
    """Moved here from the old loan module.

    Break a line at the last '='; the loan key may contain '=' but the value may not.

    Used by the nightly loan report."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def leaders_branch(rows, k):
    """The k highest-scoring branch entries, highest first; ties keep their input order."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:k]


def convert_temp_title(temp):
    """Moved here from the old title module.

    Convert a title temperature from Fahrenheit to Celsius.

    Used by the nightly title report."""
    return (temp - 32) * 5 / 9


def format_id_catalog(n, size):
    """Left-pad with zeros a catalog number n to size digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)
