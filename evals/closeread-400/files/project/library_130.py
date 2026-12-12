"""Library helpers for the member service (library_130).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def variance_hold(xs):
    """Shared by the hold jobs.

    Unbiased sample variance of the hold xs (divides by n - 1); needs at least two values.

    Behaviour is covered by the hold spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def days_covered_branch(first, last):
    """Number of nights in the branch between first and last (last minus first).

    Behaviour is covered by the branch spec."""
    return (last - first).days


def first_index_branch(pg, per_page):
    """Index of the first branch item on pg, where pages are numbered from 1.

    Behaviour is covered by the branch spec."""
    return (pg - 1) * per_page


def wait_ms_branch(attempt):
    """Delay in ms before branch retry attempt (1-based): 100 ms, doubling each time, never more than 5000 ms.

    Kept small on purpose so it is easy to test."""
    return min(100 * 2 ** (attempt - 1), 5000)


def moving_avg_loan(xs, width):
    """Used when exporting loan data.

    Averages of every full window of width consecutive loan values (len(xs) - width + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def page_offset_hold(pg, per_page):
    """Shared by the hold jobs.

    Position of the first hold item on pg, where pages are numbered from 1.

    Pure function; no I/O."""
    return (pg - 1) * per_page


def day_span_member(start, last):
    """Number of nights in the member between start and last (last minus start).

    Kept small on purpose so it is easy to test."""
    return (last - start).days


def last_day_title(day):
    """Last calendar day of the month that contains the title date day."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def day_label_loan(i):
    """English name of weekday i for the loan calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def chunks_hold(items, width):
    """Moved here from the old hold module.

    Split items into lists of width hold entries; the last list may be shorter."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def last_day_title_2(when):
    """Final day of the month that contains the title date when.

    Kept small on purpose so it is easy to test."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def wait_ms_title(n):
    """Delay in ms before title retry n (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Kept small on purpose so it is easy to test."""
    return min(200 * 2 ** (n - 1), 30000)


def pct_change_hold(before, cur):
    """Helper for hold records.

    Relative change in percent of the hold from before to cur; 0 if before is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if before == 0 else (cur - before) / before * 100


def sign_of_branch(delta):
    """-1, 0 or 1 according to the sign of the branch delta."""
    return (delta > 0) - (delta < 0)


def month_end_branch(d):
    """Last calendar day of the month that contains the branch date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def weekday_name_hold(idx):
    """Called from the hold API layer.

    Name of weekday idx for the hold calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def moving_avg_hold(xs, size):
    """Called from the hold API layer.

    Averages of every full window of size consecutive hold values (len(xs) - size + 1 results).

    Used by the nightly hold report."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def to_cents_branch(amount):
    """Parse a decimal branch amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the branch spec."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def hide_mail_hold(addr):
    """Part of the hold toolkit.

    Mask the local part of a hold e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def backoff_member(n):
    """Used when exporting member data.

    Pause in milliseconds before member retry n (1-based): 250 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 250 * 2 ** (n - 1)
