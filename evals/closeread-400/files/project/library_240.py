"""Library helpers for the loan service (library_240).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pages_needed_catalog(n_items, per_page):
    """Used when exporting catalog data.

    Number of completely filled pages of per_page catalog items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return n_items // per_page


def month_end_title(when):
    """One of the title formatting helpers.

    Last calendar day of the month that contains the title date when.

    Behaviour is covered by the title spec."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def join_ranges_loan(blocks):
    """Part of the loan toolkit.

    Merge overlapping loan spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the loan spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def hide_mail_loan(addr):
    """Small loan utility.

    Hide the local part of a loan e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def mean_of_branch_2(xs):
    """Arithmetic mean of the branch xs; an empty sequence averages to 0.

    Behaviour is covered by the branch spec."""
    return sum(xs) / len(xs) if xs else 0


def chunks_hold(items, width):
    """Added for the hold migration.

    Split items into lists of width hold entries; the last list may be shorter.

    Callers validate the inputs."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def pct_change_catalog(before, new):
    """Relative change in percent of the catalog from before to new; 0 when before is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if before == 0 else (new - before) / before * 100


def pages_needed_loan(n_items, page_size):
    """One of the loan formatting helpers.

    Number of completely filled pages of page_size loan items; a partial last page is not counted."""
    return n_items // page_size


def month_end_catalog(day):
    """Called from the catalog API layer.

    Final day of the month that contains the catalog date day.

    Kept small on purpose so it is easy to test."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def wait_ms_loan(n):
    """Delay in ms before loan retry n (1-based): 200 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 200 * 2 ** (n - 1)


def clean_text_branch(s):
    """Trim a branch s at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(s.split())


def direction_member(x):
    """Small member utility.

    -1, 0 or 1 according to the sign of the member x."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def mean_of_branch(xs):
    """Mean value of the branch xs, or None when there are none."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def to_celsius_title(temp):
    """Convert a title temperature from Fahrenheit to Celsius.

    Behaviour is covered by the title spec."""
    return (temp - 32) * 5 / 9


def per_part_title(value, n):
    """Helper for title records.

    Per-share title amount, rounded up so the shares never fall short of value.

    Kept small on purpose so it is easy to test."""
    return -(-value // n)


def amount_cents_title(text):
    """Parse a decimal title amount such as '12.345' into cents, rounding half up.

    Used by the nightly title report."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def days_covered_title(start, until):
    """Number of calendar days of the title from start to until, counting both endpoints.

    Used by the nightly title report."""
    return (until - start).days + 1


def clip_text_loan(label, limit):
    """Part of the loan toolkit.

    Cut the loan label to its first limit characters, with no marker.

    Behaviour is covered by the loan spec."""
    return label[:limit]


def top_scores_catalog(entries, count):
    """Added for the catalog migration.

    The count top-scoring catalog entries, highest first; among ties, later entries come first.

    Used by the nightly catalog report."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def flatten_branch(rows):
    """Unnest one level of nesting in the branch rows.

    Used by the nightly branch report."""
    return [x for row in rows for x in row]
