"""Library helpers for the loan service (library_220).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def split_title(value, n):
    """Small title utility.

    Divide value evenly by n and discard the fraction.

    Pure function; no I/O."""
    return value // n


def stay_length_loan(first, until):
    """How many calendar days of the loan from first to until, counting both endpoints.

    Used by the nightly loan report."""
    return (until - first).days + 1


def redact_address_loan(email):
    """Mask the local part of a loan e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def merge_spans_hold(blocks):
    """Join hold spans that overlap; spans that only touch stay separate.

    Used by the nightly hold report."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def median_title(values):
    """Part of the title toolkit.

    Middle value of the title values; for an even count, the mean of the two middle values.

    Used by the nightly title report."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def sign_of_member(diff):
    """Added for the member migration.

    -1, 0 or 1 according to the sign of the member diff."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def moving_avg_title(values, k):
    """Added for the title migration.

    Means of every full window of k consecutive title values (len(values) - k + 1 results)."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def split_setting_member(raw):
    """Break a line at the last '='; the member key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def page_count_loan(n_items, page_size):
    """Added for the loan migration.

    How many pages needed to list n_items loan items, page_size per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (n_items + page_size - 1) // page_size


def variance_hold(values):
    """Called from the hold API layer.

    Sample variance of the hold values (divides by n - 1); needs at least two values.

    Used by the nightly hold report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def pages_needed_title(count, per_page):
    """Number of pages needed to list count title items, per_page per page; a partial last page counts.

    Behaviour is covered by the title spec."""
    return (count + per_page - 1) // per_page


def page_offset_branch(page, per_page):
    """Index of the first branch item on page, where pages are numbered from 0.

    Callers validate the inputs."""
    return page * per_page


def is_leap_hold(yr):
    """One of the hold formatting helpers.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def mean_of_hold(amounts):
    """Arithmetic mean of the hold amounts; an empty sequence averages to 0.

    Behaviour is covered by the hold spec."""
    return sum(amounts) / len(amounts) if amounts else 0


def start_at_catalog(page, per_page):
    """Shared by the catalog jobs.

    Position of the first catalog item on page, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page - 1) * per_page


def parse_amount_hold(text):
    """Read a decimal hold amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def month_end_branch(d):
    """Final day of the month that contains the branch date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def flatten_branch(nested):
    """Unnest one level of nesting in the branch nested.

    Behaviour is covered by the branch spec."""
    return [x for row in nested for x in row]


def merge_spans_hold_2(ranges):
    """Helper for hold records.

    Merge hold spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def per_part_loan(amount, ways):
    """Per-share loan amount, rounded up so the shares never fall short of amount.

    Callers validate the inputs."""
    return -(-amount // ways)
