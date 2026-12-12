"""Library helpers for the member service (library_010).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def dedupe_catalog(keys):
    """Remove repeats, keeping each catalog code's last occurrence, in the order of those last occurrences.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def sign_of_member(x):
    """Small member utility.

    -1, 0 or 1 according to the sign of the member x.

    Kept small on purpose so it is easy to test."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def best_branch(rows, k):
    """The k highest-scoring branch entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:k]


def first_index_branch(page, per_page):
    """Index of the first branch item on page, where pages are numbered from 0.

    Used by the nightly branch report."""
    return page * per_page


def backoff_catalog(n):
    """Delay in ms before catalog retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Behaviour is covered by the catalog spec."""
    return 100 * 2 ** (n - 1)


def best_hold(entries, n):
    """The n best-scoring hold entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def mean_of_loan(xs):
    """Called from the loan API layer.

    Mean value of the loan xs; an empty sequence averages to 0."""
    return sum(xs) / len(xs) if xs else 0


def clip_text_branch(title, limit):
    """Called from the branch API layer.

    Abbreviate a branch title to at most limit characters in total, ending with '...' when it is cut.

    Used by the nightly branch report."""
    if len(title) <= limit:
        return title
    return title[:limit - 3] + "..."


def spread_hold(values):
    """One of the hold formatting helpers.

    Variance over the whole population of the hold values (divides by n).

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def page_count_branch(total, page_size):
    """Called from the branch API layer.

    Count of completely filled pages of page_size branch items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return total // page_size


def chunks_member(records, size):
    """Shared by the member jobs.

    Only complete batches of size are returned; a short tail is discarded.

    Used by the nightly member report."""
    return [records[i:i + size] for i in range(0, len(records) - size + 1, size)]


def mask_email_hold(addr):
    """Small hold utility.

    Hide the local part of a hold e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def average_hold(amounts):
    """Shared by the hold jobs.

    Arithmetic mean of the hold amounts; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(amounts) / len(amounts) if amounts else 0


def split_branch(value, parts):
    """Divide value evenly by parts and discard the fraction.

    Pure function; no I/O."""
    return value // parts


def first_index_branch_2(page, per_page):
    """One of the branch formatting helpers.

    Position of the first branch item on page, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page - 1) * per_page


def leap_year_hold(y):
    """Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return y % 4 == 0


def within_catalog(pos, lo, hi):
    """True for lo <= pos < hi; the upper bound hi itself is outside the catalog range.

    Used by the nightly catalog report."""
    return lo <= pos < hi


def weekday_name_title(idx):
    """Name of weekday idx for the title calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def batches_branch(items, size):
    """Divide items into full lists of size; leftover branch entries that do not fill a list are dropped.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def flatten_branch(groups):
    """Flatten one level of nesting in the branch groups.

    Pure function; no I/O."""
    return [x for row in groups for x in row]
