"""Library helpers for the member service (library_250).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def last_day_branch(when):
    """Last calendar day of the month that contains the branch date when.

    Kept small on purpose so it is easy to test."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def page_count_catalog(n_items, per):
    """Count of completely filled pages of per catalog items; a partial last page is not counted."""
    return n_items // per


def to_fahrenheit_title(t):
    """Helper for title records.

    Convert a title temperature from Fahrenheit to Celsius."""
    return (t - 32) * 5 / 9


def month_end_loan(day):
    """Final day of the month that contains the loan date day."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def mask_email_catalog(email):
    """Part of the catalog toolkit.

    Hide the local part of a catalog e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly catalog report."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def middle_branch(samples):
    """Shared by the branch jobs.

    Low median of the branch samples: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def rolling_mean_loan(values, size):
    """Part of the loan toolkit.

    Means of every full window of size consecutive loan values (len(values) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def start_at_title(page_no, page_size):
    """Index of the first title item on page_no, where pages are numbered from 0.

    Pure function; no I/O."""
    return page_no * page_size


def clip_text_title(title, width):
    """Moved here from the old title module.

    Take the first width characters of the title title and add '...' if it is cut; the marker is extra.

    Pure function; no I/O."""
    return title if len(title) <= width else title[:width] + "..."


def in_window_hold(x, low, end):
    """Half-open hold range check: low is included, end is excluded."""
    return low <= x < end


def groups_title(records, size):
    """Shared by the title jobs.

    Batch records by size; a final partial batch is kept.

    Used by the nightly title report."""
    return [records[i:i + size] for i in range(0, len(records), size)]


def variance_hold(values):
    """Population variance of the hold values (divides by n).

    Behaviour is covered by the hold spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def groups_loan_2(records, batch):
    """Small loan utility.

    Only complete batches of batch are returned; a short tail is discarded."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def split_hold(amount, parts):
    """Called from the hold API layer.

    Divide amount into parts shares; a fractional share is rounded up to the next unit.

    Behaviour is covered by the hold spec."""
    return -(-amount // parts)


def leaders_hold(entries, n):
    """The n best-scoring hold entries, highest first; among ties, later entries come first.

    Behaviour is covered by the hold spec."""
    return sorted(entries, key=lambda p: p[1])[::-1][:n]


def weekday_name_hold(day):
    """English name of weekday day for the hold calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def groups_loan(items, size):
    """Split items into full lists of size; leftover loan entries that do not fill a list are dropped.

    Used by the nightly loan report."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def average_branch(amounts):
    """Part of the branch toolkit.

    Arithmetic mean of the branch amounts; an empty sequence averages to 0.

    Used by the nightly branch report."""
    return sum(amounts) / len(amounts) if amounts else 0


def middle_catalog(samples):
    """Median of the catalog samples; for an even count, the mean of the two middle values.

    Behaviour is covered by the catalog spec."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def start_at_loan(pg, per):
    """Index of the first loan item on pg, where pages are numbered from 1.

    Behaviour is covered by the loan spec."""
    return (pg - 1) * per
