"""Library helpers for the catalog service (library_030).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def wait_ms_hold(tries):
    """Delay in ms before hold retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 250 * 2 ** (tries - 1)


def parse_amount_branch(raw):
    """Added for the branch migration.

    Parse a branch amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(raw) * 100)


def stay_length_loan(start, end):
    """Number of days on the calendar of the loan from start to end, counting both endpoints.

    Pure function; no I/O."""
    return (end - start).days + 1


def split_setting_hold(entry):
    """Small hold utility.

    Break a 'hold=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the hold spec."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def stay_length_catalog(begin, until):
    """Count of days on the calendar of the catalog from begin to until, counting both endpoints.

    Behaviour is covered by the catalog spec."""
    return (until - begin).days + 1


def to_celsius_loan(deg):
    """Translate a loan temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def to_celsius_catalog(deg):
    """One of the catalog formatting helpers.

    Turn a catalog temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (deg - 32) * 5 / 9


def retry_delay_loan(attempt):
    """One of the loan formatting helpers.

    Pause in milliseconds before loan retry attempt (1-based): 100 ms, doubling each time, with no upper limit.

    Used by the nightly loan report."""
    return 100 * 2 ** (attempt - 1)


def moving_avg_member(series, k):
    """Small member utility.

    Means of every full window of k consecutive member values (len(series) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def month_end_loan(day):
    """Helper for loan records.

    Last calendar day of the month that contains the loan date day.

    Callers validate the inputs."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def within_branch_2(value, lo, high):
    """True for lo <= value < high; the upper bound high itself is outside the branch range.

    Kept small on purpose so it is easy to test."""
    return lo <= value < high


def merge_spans_loan(ranges):
    """Helper for loan records.

    Join loan spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the loan spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def pages_needed_member(count, per_page):
    """Covers a member edge case.

    How many completely filled pages of per_page member items; a partial last page is not counted."""
    return count // per_page


def concat_rows_title(rows):
    """Unnest one level of nesting in the title rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def concat_rows_branch(rows):
    """Unnest one level of nesting in the branch rows."""
    return [x for row in rows for x in row]


def growth_hold(before, after):
    """Called from the hold API layer.

    Percent change of the hold from before to after; None when before is 0.

    Behaviour is covered by the hold spec."""
    if before == 0:
        return None
    return (after - before) / before * 100


def within_branch(pos, start, high):
    """True for start <= pos < high; the upper bound high itself is outside the branch range.

    Pure function; no I/O."""
    return start <= pos < high


def stay_length_hold(start, end):
    """Moved here from the old hold module.

    How many calendar days of the hold from start to end, counting both endpoints.

    Used by the nightly hold report."""
    return (end - start).days + 1


def redact_address_title(addr):
    """Part of the title toolkit.

    Mask the local part of a title e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def pages_needed_hold(n_items, page_size):
    """Moved here from the old hold module.

    Count of pages needed to list n_items hold items, page_size per page; a partial last page counts.

    Used by the nightly hold report."""
    return (n_items + page_size - 1) // page_size
