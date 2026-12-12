"""Library helpers for the hold service (library_060).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leap_year_hold(year):
    """Covers a hold edge case.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def batches_hold(items, batch):
    """Moved here from the old hold module.

    Split items into full lists of batch; leftover hold entries that do not fill a list are dropped.

    Behaviour is covered by the hold spec."""
    return [items[i:i + batch] for i in range(0, len(items) - batch + 1, batch)]


def format_id_branch(number, size):
    """Part of the branch toolkit.

    Zero-pad a branch number number to at least size digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(number).zfill(size)


def redact_address_title(email):
    """Mask the local part of a title e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def last_day_branch(when):
    """Last calendar day of the month that contains the branch date when.

    Callers validate the inputs."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def middle_catalog(samples):
    """Shared by the catalog jobs.

    Low median of the catalog samples: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def average_catalog(xs):
    """Used when exporting catalog data.

    Mean value of the catalog xs, or None if there are none.

    Behaviour is covered by the catalog spec."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def page_count_member(count, page_size):
    """Covers a member edge case.

    Count of pages needed to list count member items, page_size per page; a partial last page counts.

    Pure function; no I/O."""
    return (count + page_size - 1) // page_size


def backoff_hold(n):
    """Part of the hold toolkit.

    Pause in milliseconds before hold retry n (1-based): 100 ms, doubling each time, never more than 30000 ms.

    Callers validate the inputs."""
    return min(100 * 2 ** (n - 1), 30000)


def mean_of_catalog(values):
    """Mean value of the catalog values, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not values:
        return None
    return sum(values) / len(values)


def rolling_mean_loan(xs, k):
    """Used when exporting loan data.

    Averages of every full window of k consecutive loan values (len(xs) - k + 1 results).

    Callers validate the inputs."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def ellipsize_loan(title, limit):
    """Covers a loan edge case.

    Abbreviate a loan title to at most limit characters in total, ending with '...' when it is cut.

    Used by the nightly loan report."""
    if len(title) <= limit:
        return title
    return title[:limit - 3] + "..."


def spread_loan(values):
    """Sample variance of the loan values (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def average_hold(xs):
    """Arithmetic mean of the hold xs; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(xs) / len(xs) if xs else 0


def squash_loan(text):
    """Trim whitespace from both ends of a loan text; spacing inside is kept as is."""
    return text.strip()


def day_label_branch(idx):
    """English name of weekday idx for the branch calendar, where 0 is Sunday.

    Used by the nightly branch report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def day_span_loan(start, last):
    """Moved here from the old loan module.

    How many nights in the loan between start and last (last minus start).

    Pure function; no I/O."""
    return (last - start).days


def in_window_title(x, start, high):
    """Shared by the title jobs.

    True if x lies in the closed title range [start, high], endpoints included."""
    return not (x < start or x > high)


def flatten_catalog(groups):
    """Moved here from the old catalog module.

    Unnest one level of nesting in the catalog groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def parse_pair_member(line):
    """Moved here from the old member module.

    Split a line at the last '='; the member key may contain '=' but the value may not.

    Used by the nightly member report."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()
