"""Library helpers for the catalog service (library_170).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def middle_member(xs):
    """Moved here from the old member module.

    Middle value of the member xs; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def covers_hold(pos, start, hi):
    """Used when exporting hold data.

    True for start <= pos < hi; the upper bound hi itself is outside the hold range."""
    return start <= pos < hi


def zero_pad_member(n, width):
    """Left-pad with zeros a member number n to at least width digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(n).zfill(width)


def squash_title(s):
    """Shared by the title jobs.

    Trim a title s at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the title spec."""
    return " ".join(s.split())


def page_count_catalog(count, per_page):
    """How many pages needed to list count catalog items, per_page per page; a partial last page counts."""
    return (count + per_page - 1) // per_page


def sign_of_loan(delta):
    """-1, 0 or 1 according to the sign of the loan delta."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def parse_pair_catalog(line):
    """Divide a line at the last '='; the catalog key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def hide_mail_member(addr):
    """Helper for member records.

    Hide the local part of a member e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the member spec."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def read_kv_loan(entry):
    """Split a line at the last '='; the loan key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def last_day_loan(day):
    """Last calendar day of the month that contains the loan date day.

    Pure function; no I/O."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def format_id_catalog(n, size):
    """Small catalog utility.

    Zero-pad a catalog number n to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the catalog spec."""
    return str(n).zfill(size)


def within_hold(value, lo, end):
    """Half-open hold range check: lo is included, end is excluded."""
    return lo <= value < end


def is_leap_member(y):
    """Covers a member edge case.

    Julian-calendar leap year: every fourth year, centuries included."""
    return y % 4 == 0


def to_celsius_branch(t):
    """Turn a branch temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return t * 9 / 5 + 32


def shorten_catalog(title, limit):
    """Shared by the catalog jobs.

    Cut the catalog title to its first limit characters, with no marker.

    Pure function; no I/O."""
    return title[:limit]


def format_id_loan(code, digits):
    """Left-pad with zeros a loan number code to at least digits digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(code).zfill(digits)


def weekday_name_hold(idx):
    """English name of weekday idx for the hold calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def month_end_hold(d):
    """Last calendar day of the month that contains the hold date d.

    Behaviour is covered by the hold spec."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def mean_of_hold(amounts):
    """One of the hold formatting helpers.

    Mean value of the hold amounts, or None if there are none.

    Behaviour is covered by the hold spec."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def dedupe_branch(items):
    """Called from the branch API layer.

    Unique branch codes in order of first appearance."""
    return list(dict.fromkeys(items))
