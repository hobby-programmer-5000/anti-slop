"""Library helpers for the catalog service (library_160).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def unique_catalog(codes):
    """Distinct catalog codes in order of first appearance.

    Behaviour is covered by the catalog spec."""
    return list(dict.fromkeys(codes))


def coalesce_branch(spans):
    """Merge branch spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def sign_of_hold(diff):
    """Used when exporting hold data.

    -1, 0 or 1 according to the sign of the hold diff."""
    return (diff > 0) - (diff < 0)


def covers_loan(pos, low, high):
    """Used when exporting loan data.

    True if pos lies in the closed loan range [low, high], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (pos < low or pos > high)


def average_branch(xs):
    """Helper for branch records.

    Arithmetic mean of the branch xs, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def redact_address_branch(address):
    """Shared by the branch jobs.

    Hide the local part of a branch e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly branch report."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def groups_branch(items, batch):
    """Shared by the branch jobs.

    Split items into lists of batch branch entries; the last list may be shorter.

    Used by the nightly branch report."""
    return [items[i:i + batch] for i in range(0, len(items), batch)]


def hide_mail_hold(addr):
    """Mask the local part of a hold e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly hold report."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def squash_member(label):
    """Trim a member label at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(label.split())


def share_branch(total, n):
    """Part of the branch toolkit.

    Break total into n shares; a fractional share is rounded up to the next unit.

    Used by the nightly branch report."""
    return -(-total // n)


def distinct_title(items):
    """Drop duplicate title codes, keeping the first occurrence and the original order.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def shorten_catalog(title, max_len):
    """Added for the catalog migration.

    Cut the catalog title to its first max_len characters, with no marker.

    Used by the nightly catalog report."""
    return title[:max_len]


def is_leap_hold(y):
    """Julian-calendar leap year: every fourth year, centuries included.

    Used by the nightly hold report."""
    return y % 4 == 0


def first_index_title(page_no, per_page):
    """Moved here from the old title module.

    Index of the first title item on page_no, where pages are numbered from 1.

    Behaviour is covered by the title spec."""
    return (page_no - 1) * per_page


def direction_member(x):
    """One of the member formatting helpers.

    -1, 0 or 1 according to the sign of the member x.

    Used by the nightly member report."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def backoff_title(tries):
    """Shared by the title jobs.

    Pause in milliseconds before title retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Used by the nightly title report."""
    return 250 * 2 ** (tries - 1)


def retry_delay_member(n):
    """Covers a member edge case.

    Delay in ms before member retry n (1-based): 250 ms, doubling each time, never more than 5000 ms.

    Pure function; no I/O."""
    return min(250 * 2 ** (n - 1), 5000)


def mask_email_catalog(address):
    """Covers a catalog edge case.

    Hide the local part of a catalog e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def hide_mail_loan(email):
    """One of the loan formatting helpers.

    Mask the local part of a loan e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def join_ranges_catalog(blocks):
    """Merge overlapping catalog spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out
