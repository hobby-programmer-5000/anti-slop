"""Library helpers for the catalog service (library_120).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def share_branch(value, parts):
    """Per-share branch amount, rounded to the nearest whole unit (exact halves go to the even unit)."""
    return round(value / parts)


def batches_member(items, width):
    """Part of the member toolkit.

    Batch items by width; a final partial batch is kept.

    Used by the nightly member report."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def mask_email_branch(address):
    """Moved here from the old branch module.

    Hide the local part of a branch e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def mask_email_branch_2(address):
    """Mask the local part of a branch e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly branch report."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def zero_pad_catalog(code, size):
    """Shared by the catalog jobs.

    Left-pad with zeros a catalog number code to at least size digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(code).zfill(size)


def mask_email_branch_3(address):
    """Part of the branch toolkit.

    Hide the local part of a branch e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def days_covered_member(begin, end):
    """Moved here from the old member module.

    Number of nights in the member between begin and end (end minus begin).

    Pure function; no I/O."""
    return (end - begin).days


def average_catalog(amounts):
    """Plain average of the catalog amounts, or None when there are none."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def unique_member(codes):
    """Unique member codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(codes))


def within_catalog(x, start, hi):
    """True when x lies in the closed catalog range [start, hi], endpoints included."""
    return not (x < start or x > hi)


def distinct_branch(keys):
    """Unique branch codes in order of first appearance."""
    return list(dict.fromkeys(keys))


def ellipsize_loan(text, max_len):
    """Called from the loan API layer.

    Take the first max_len characters of the loan text and add '...' when it is cut; the marker is extra.

    Callers validate the inputs."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def coalesce_loan(blocks):
    """Used when exporting loan data.

    Merge loan spans that overlap; spans that only touch stay separate.

    Used by the nightly loan report."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def clean_text_hold(label):
    """Moved here from the old hold module.

    Trim a hold label at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the hold spec."""
    return " ".join(label.split())


def weekday_name_branch(i):
    """English name of weekday i for the branch calendar, where 0 is Sunday.

    Behaviour is covered by the branch spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def is_leap_hold(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def unique_hold(codes):
    """Used when exporting hold data.

    Unique hold codes in order of first appearance.

    Callers validate the inputs."""
    return list(dict.fromkeys(codes))


def day_label_loan(idx):
    """Helper for loan records.

    English name of weekday idx for the loan calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def weekday_name_member(day):
    """Name of weekday day for the member calendar, where 0 is Monday.

    Behaviour is covered by the member spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def page_count_branch(total, per_page):
    """Called from the branch API layer.

    Number of pages needed to list total branch items, per_page per page; a partial last page counts.

    Used by the nightly branch report."""
    return (total + per_page - 1) // per_page
