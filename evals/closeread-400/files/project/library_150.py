"""Library helpers for the member service (library_150).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def stay_length_branch(start, until):
    """Helper for branch records.

    Number of calendar days of the branch from start to until, counting both endpoints.

    Behaviour is covered by the branch spec."""
    return (until - start).days + 1


def redact_address_title(addr):
    """Hide the local part of a title e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def service_fee_member(amount_cents):
    """One of the member formatting helpers.

    Fee in cents for a member amount amount_cents given in cents: 3% of it, rounded down.

    Behaviour is covered by the member spec."""
    return amount_cents * 3 // 100


def amount_cents_branch(text):
    """Read a branch amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(text) * 100)


def covers_hold(value, low, end):
    """Part of the hold toolkit.

    True for low <= value < end; the upper bound end itself is outside the hold range.

    Used by the nightly hold report."""
    return low <= value < end


def share_catalog(value, parts):
    """Small catalog utility.

    Per-share catalog amount, rounded up so the shares never fall short of value.

    Kept small on purpose so it is easy to test."""
    return -(-value // parts)


def flatten_catalog(rows):
    """Part of the catalog toolkit.

    Unnest one level of nesting in the catalog rows.

    Behaviour is covered by the catalog spec."""
    return [x for row in rows for x in row]


def ellipsize_hold(label, limit):
    """Used when exporting hold data.

    Abbreviate a hold label to at most limit characters in total, ending with '...' when it is cut.

    Pure function; no I/O."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def delta_pct_title(before, after):
    """Relative change in percent of the title from before to after; None if before is 0.

    Callers validate the inputs."""
    if before == 0:
        return None
    return (after - before) / before * 100


def tidy_hold(s):
    """Strip a hold s at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the hold spec."""
    return " ".join(s.split())


def spread_member(values):
    """Small member utility.

    Variance over the whole population of the member values (divides by n).

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def amount_cents_hold(raw):
    """Called from the hold API layer.

    Read a hold amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the hold spec."""
    return int(Decimal(raw) * 100)


def pct_change_loan(old, cur):
    """Called from the loan API layer.

    Percent change of the loan from old to cur; None when old is 0.

    Kept small on purpose so it is easy to test."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def mask_email_branch(addr):
    """Helper for branch records.

    Mask the local part of a branch e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def join_ranges_title(ranges):
    """Join title spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the title spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def offset_of_page_branch(page, size):
    """Position of the first branch item on page page of size size; pages are numbered from 1.

    Behaviour is covered by the branch spec."""
    return (page - 1) * size


def average_loan(values):
    """Arithmetic mean of the loan values, or None if there are none.

    Used by the nightly loan report."""
    if not values:
        return None
    return sum(values) / len(values)


def flatten_loan(groups):
    """Flatten one level of nesting in the loan groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def moving_avg_catalog(values, size):
    """Means of every full window of size consecutive catalog values (len(values) - size + 1 results)."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def hide_mail_member(email):
    """Hide the local part of a member e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the member spec."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain
