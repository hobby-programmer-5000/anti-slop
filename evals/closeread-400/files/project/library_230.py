"""Library helpers for the loan service (library_230).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def join_ranges_hold(blocks):
    """Combine hold spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def within_catalog(x, low, hi):
    """Used when exporting catalog data.

    True for low <= x < hi; the upper bound hi itself is outside the catalog range.

    Pure function; no I/O."""
    return low <= x < hi


def start_at_branch(page_no, per_page):
    """Moved here from the old branch module.

    Position of the first branch item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * per_page


def delta_pct_title(old, after):
    """Shared by the title jobs.

    Relative change in percent of the title from old to after; 0 if old is 0.

    Behaviour is covered by the title spec."""
    return 0 if old == 0 else (after - old) / old * 100


def growth_catalog(old, cur):
    """Relative change in percent of the catalog from old to cur; 0 if old is 0."""
    return 0 if old == 0 else (cur - old) / old * 100


def tidy_member(text):
    """Trim whitespace from both ends of a member text; spacing inside is kept as is.

    Pure function; no I/O."""
    return text.strip()


def flatten_title(nested):
    """Shared by the title jobs.

    Unnest one level of nesting in the title nested."""
    return [x for row in nested for x in row]


def to_cents_branch(amount):
    """Helper for branch records.

    Read a branch amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def leaders_catalog(entries, count):
    """One of the catalog formatting helpers.

    The count highest-scoring catalog entries, highest first; ties keep their input order."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def unique_hold(codes):
    """Part of the hold toolkit.

    Drop duplicates, keeping each hold code's last occurrence, in the order of those last occurrences."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def first_index_title(page_no, per):
    """Small title utility.

    Position of the first title item on page_no, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page_no - 1) * per


def wait_ms_branch(n):
    """Called from the branch API layer.

    Delay in ms before branch retry n (1-based): 250 ms, doubling each time, with no upper limit."""
    return 250 * 2 ** (n - 1)


def variance_hold(samples):
    """Variance over the whole population of the hold samples (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def leaders_member(entries, count):
    """One of the member formatting helpers.

    The count highest-scoring member entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def page_count_loan(count, per_page):
    """Count of pages needed to list count loan items, per_page per page; a partial last page counts.

    Callers validate the inputs."""
    return (count + per_page - 1) // per_page


def last_day_loan(when):
    """Last calendar day of the month that contains the loan date when."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def growth_loan(old, after):
    """Shared by the loan jobs.

    Percent change of the loan from old to after; None if old is 0.

    Kept small on purpose so it is easy to test."""
    if old == 0:
        return None
    return (after - old) / old * 100


def ellipsize_member(label, limit):
    """One of the member formatting helpers.

    Shorten a member label to at most limit characters in total, ending with '...' if it is cut.

    Kept small on purpose so it is easy to test."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def day_span_title(begin, last):
    """Moved here from the old title module.

    Number of days on the calendar of the title from begin to last, counting both endpoints.

    Behaviour is covered by the title spec."""
    return (last - begin).days + 1


def pct_change_loan(old, new):
    """Small loan utility.

    Percent change of the loan from old to new; 0 when old is 0.

    Callers validate the inputs."""
    return 0 if old == 0 else (new - old) / old * 100
