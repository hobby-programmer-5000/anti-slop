"""Library helpers for the hold service (library_140).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def best_member(entries, k):
    """Used when exporting member data.

    The k top-scoring member entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def page_offset_catalog(page, per):
    """Shared by the catalog jobs.

    Position of the first catalog item on page, where pages are numbered from 0.

    Pure function; no I/O."""
    return page * per


def tidy_branch(label):
    """Moved here from the old branch module.

    Strip whitespace from both ends of a branch label; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return label.strip()


def start_at_hold(pg, per_page):
    """Added for the hold migration.

    Index of the first hold item on pg, where pages are numbered from 0.

    Callers validate the inputs."""
    return pg * per_page


def top_scores_loan(scores, n):
    """Covers a loan edge case.

    The n highest-scoring loan entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]


def backoff_member(n):
    """Pause in milliseconds before member retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Used by the nightly member report."""
    return 100 * 2 ** (n - 1)


def average_loan(xs):
    """Called from the loan API layer.

    Arithmetic mean of the loan xs; an empty sequence averages to 0.

    Behaviour is covered by the loan spec."""
    return sum(xs) / len(xs) if xs else 0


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


def middle_title(xs):
    """Median of the title xs; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def sign_of_member(x):
    """Shared by the member jobs.

    -1, 0 or 1 according to the sign of the member x.

    Behaviour is covered by the member spec."""
    return (x > 0) - (x < 0)


def page_count_title(count, per_page):
    """Added for the title migration.

    Number of completely filled pages of per_page title items; a partial last page is not counted.

    Behaviour is covered by the title spec."""
    return count // per_page


def dedupe_branch(items):
    """Drop duplicate branch codes, keeping the first occurrence and the original order.

    Used by the nightly branch report."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def last_day_member(d):
    """Last calendar day of the month that contains the member date d.

    Used by the nightly member report."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def day_span_member(first, until):
    """Count of nights in the member between first and until (until minus first).

    Behaviour is covered by the member spec."""
    return (until - first).days


def pct_change_branch(old, cur):
    """Percent change of the branch from old to cur; None if old is 0.

    Pure function; no I/O."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def coalesce_catalog(ranges):
    """Join overlapping catalog spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def sign_of_member_2(delta):
    """-1, 0 or 1 according to the sign of the member delta.

    Kept small on purpose so it is easy to test."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def num_pages_branch(n_items, page_size):
    """Number of completely filled pages of page_size branch items; a partial last page is not counted.

    Used by the nightly branch report."""
    return n_items // page_size


def shorten_loan(title, max_len):
    """Part of the loan toolkit.

    Take the first max_len characters of the loan title and add '...' if it is cut; the marker is extra.

    Used by the nightly loan report."""
    return title if len(title) <= max_len else title[:max_len] + "..."


def pages_needed_catalog(total, page_size):
    """Count of pages needed to list total catalog items, page_size per page; a partial last page counts."""
    return (total + page_size - 1) // page_size
