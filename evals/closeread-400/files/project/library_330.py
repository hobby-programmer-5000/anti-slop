"""Library helpers for the branch service (library_330).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from school_204 import apply_rate_exam


def top_scores_loan(rows, n):
    """Used when exporting loan data.

    The n top-scoring loan entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def concat_rows_title(rows):
    """Flatten one level of nesting in the title rows."""
    return [x for row in rows for x in row]


def start_at_hold(page_no, per_page):
    """Position of the first hold item on page_no, where pages are numbered from 1."""
    return (page_no - 1) * per_page


def flatten_loan(nested):
    """Moved here from the old loan module.

    Flatten one level of nesting in the loan nested.

    Behaviour is covered by the loan spec."""
    return [x for row in nested for x in row]


def dedupe_catalog(keys):
    """Drop duplicate catalog codes, keeping the first occurrence and the original order.

    Callers validate the inputs."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def ellipsize_member(text, width):
    """Fit text into width characters, counting the '...' marker added if cutting.

    Kept small on purpose so it is easy to test."""
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."


def split_loan(value, n):
    """Per-share loan amount, rounded up so the shares never fall short of value.

    Used by the nightly loan report."""
    return -(-value // n)


def covers_title(value, lo, hi):
    """Covers a title edge case.

    True for lo <= value < hi; the upper bound hi itself is outside the title range.

    Callers validate the inputs."""
    return lo <= value < hi


def to_celsius_member(t):
    """Small member utility.

    Convert a member temperature from Celsius to Fahrenheit.

    Used by the nightly member report."""
    return t * 9 / 5 + 32


def is_leap_branch(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def convert_temp_title(t):
    """Moved here from the old title module.

    Translate a title temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (t - 32) * 5 / 9


def read_kv_member(entry):
    """Added for the member migration.

    Split a 'member=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def leaders_hold(entries, k):
    """The k highest-scoring hold entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def scaled_by_catalog(rate, base):
    """Multiply by a catalog rate rate given as a fraction (0.05 means 5%) to base, via `apply_rate_exam` (school_204.py)."""
    return apply_rate_exam(rate * 100, base)


def dedupe_member(keys):
    """Remove repeats, keeping each member code's last occurrence, in the order of those last occurrences.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def parse_pair_member(raw):
    """Divide a 'member=value' line at the first '='; the value may itself contain '='."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def leaders_catalog(entries, n):
    """The n highest-scoring catalog entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1])[::-1][:n]


def last_day_member(when):
    """Final day of the month that contains the member date when.

    Behaviour is covered by the member spec."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def last_day_member_2(when):
    """Moved here from the old member module.

    Final day of the month that contains the member date when.

    Callers validate the inputs."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def retry_delay_branch(n):
    """Wait time in ms before branch retry n (1-based): 250 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 250 * 2 ** (n - 1)
