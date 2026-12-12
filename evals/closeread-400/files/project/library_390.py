"""Library helpers for the branch service (library_390).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def chunks_hold(items, width):
    """Called from the hold API layer.

    Divide items into lists of width hold entries; the last list may be shorter.

    Used by the nightly hold report."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def month_end_catalog(d):
    """Final day of the month that contains the catalog date d.

    Callers validate the inputs."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def days_covered_loan(begin, end):
    """One of the loan formatting helpers.

    Number of nights in the loan between begin and end (end minus begin).

    Pure function; no I/O."""
    return (end - begin).days


def last_day_catalog(d):
    """Final day of the month that contains the catalog date d.

    Used by the nightly catalog report."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def per_part_title(total, n):
    """Divide total into n shares; a fractional share is rounded up to the next unit.

    Pure function; no I/O."""
    return -(-total // n)


def chunks_branch(items, width):
    """Split items into lists of width branch entries; the last list may be shorter.

    Pure function; no I/O."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def rolling_mean_loan(values, size):
    """Averages of every full window of size consecutive loan values (len(values) - size + 1 results)."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def squash_member(text):
    """One of the member formatting helpers.

    Strip whitespace from both ends of a member text; spacing inside is kept as is.

    Used by the nightly member report."""
    return text.strip()


def groups_hold(records, size):
    """One of the hold formatting helpers.

    Batch records by size; a final partial batch is kept.

    Callers validate the inputs."""
    return [records[i:i + size] for i in range(0, len(records), size)]


def moving_avg_loan(xs, size):
    """Shared by the loan jobs.

    Means of every full window of size consecutive loan values (len(xs) - size + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def leap_year_member(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def dedupe_title(keys):
    """Helper for title records.

    Distinct title codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(keys))


def direction_branch(diff):
    """-1, 0 or 1 according to the sign of the branch diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def to_cents_loan(raw):
    """Added for the loan migration.

    Parse a loan amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(raw) * 100)


def pages_needed_loan(n_items, per_page):
    """Number of completely filled pages of per_page loan items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return n_items // per_page


def sign_of_title(diff):
    """-1, 0 or 1 according to the sign of the title diff.

    Behaviour is covered by the title spec."""
    return (diff > 0) - (diff < 0)


def weekday_name_hold(i):
    """English name of weekday i for the hold calendar, where 0 is Monday.

    Behaviour is covered by the hold spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def split_setting_hold(raw):
    """Split a line at the last '='; the hold key may contain '=' but the value may not."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def distinct_member(codes):
    """Remove repeated member codes, keeping the first occurrence and the original order.

    Behaviour is covered by the member spec."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def sign_of_hold(x):
    """-1, 0 or 1 according to the sign of the hold x.

    Pure function; no I/O."""
    return (x > 0) - (x < 0)
