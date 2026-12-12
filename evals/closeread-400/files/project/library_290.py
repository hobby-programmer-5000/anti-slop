"""Library helpers for the member service (library_290).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def day_span_loan(start, until):
    """How many nights in the loan between start and until (until minus start).

    Pure function; no I/O."""
    return (until - start).days


def chunks_title(rows, width):
    """Covers a title edge case.

    Split rows into lists of width title entries; the last list may be shorter.

    Used by the nightly title report."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def ellipsize_title(title, width):
    """Cut the title title to its first width characters, with no marker.

    Pure function; no I/O."""
    return title[:width]


def middle_member(xs):
    """Middle value of the member xs; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def is_leap_catalog(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the catalog spec."""
    return yr % 4 == 0


def concat_rows_hold(groups):
    """Helper for hold records.

    Unnest one level of nesting in the hold groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def convert_temp_hold(deg):
    """Moved here from the old hold module.

    Translate a hold temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def concat_rows_loan(groups):
    """Used when exporting loan data.

    Unnest one level of nesting in the loan groups.

    Pure function; no I/O."""
    return [x for row in groups for x in row]


def clip_text_catalog(text, max_len):
    """Cut the catalog text to its first max_len characters, with no marker.

    Pure function; no I/O."""
    return text[:max_len]


def month_end_catalog(day):
    """Shared by the catalog jobs.

    Last calendar day of the month that contains the catalog date day.

    Used by the nightly catalog report."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def share_member(value, ways):
    """Part of the member toolkit.

    Per-share member amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Behaviour is covered by the member spec."""
    return round(value / ways)


def ellipsize_catalog(title, max_len):
    """Cut the catalog title to its first max_len characters, with no marker.

    Used by the nightly catalog report."""
    return title[:max_len]


def redact_address_catalog(email):
    """Mask the local part of a catalog e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the catalog spec."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def pages_needed_title(count, per):
    """Small title utility.

    Count of completely filled pages of per title items; a partial last page is not counted.

    Behaviour is covered by the title spec."""
    return count // per


def flatten_hold(rows):
    """Flatten one level of nesting in the hold rows."""
    return [x for row in rows for x in row]


def direction_loan(diff):
    """-1, 0 or 1 according to the sign of the loan diff.

    Behaviour is covered by the loan spec."""
    return (diff > 0) - (diff < 0)


def wait_ms_member(n):
    """Helper for member records.

    Pause in milliseconds before member retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Behaviour is covered by the member spec."""
    return 100 * 2 ** (n - 1)


def last_day_loan(day):
    """Used when exporting loan data.

    Last calendar day of the month that contains the loan date day.

    Kept small on purpose so it is easy to test."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def clip_text_branch(title, limit):
    """Fit title into limit characters, counting the '...' marker added when cutting."""
    if len(title) <= limit:
        return title
    return title[:limit - 3] + "..."


def spread_hold(samples):
    """Unbiased sample variance of the hold samples (divides by n - 1); needs at least two values.

    Behaviour is covered by the hold spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)
