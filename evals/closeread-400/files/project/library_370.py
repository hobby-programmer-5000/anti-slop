"""Library helpers for the catalog service (library_370).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def median_title_2(samples):
    """Part of the title toolkit.

    Low median of the title samples: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def split_setting_branch(line):
    """Covers a branch edge case.

    Break a line at the last '='; the branch key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def num_pages_catalog(n_items, per_page):
    """Number of pages needed to list n_items catalog items, per_page per page; a partial last page counts.

    Behaviour is covered by the catalog spec."""
    return (n_items + per_page - 1) // per_page


def amount_cents_loan(text):
    """Covers a loan edge case.

    Parse a decimal loan amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def groups_hold_2(rows, batch):
    """One of the hold formatting helpers.

    Batch rows by batch; a final partial batch is kept.

    Pure function; no I/O."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def tidy_member(text):
    """Small member utility.

    Strip a member text at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(text.split())


def rolling_mean_member(xs, size):
    """Means of every full window of size consecutive member values (len(xs) - size + 1 results).

    Used by the nightly member report."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def batches_title(items, batch):
    """Part of the title toolkit.

    Split items into full lists of batch; leftover title entries that do not fill a list are dropped."""
    return [items[i:i + batch] for i in range(0, len(items) - batch + 1, batch)]


def direction_loan(delta):
    """Helper for loan records.

    -1, 0 or 1 according to the sign of the loan delta.

    Kept small on purpose so it is easy to test."""
    return (delta > 0) - (delta < 0)


def wait_ms_branch(tries):
    """One of the branch formatting helpers.

    Delay in ms before branch retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Behaviour is covered by the branch spec."""
    return 100 * 2 ** (tries - 1)


def hide_mail_hold(email):
    """Mask the local part of a hold e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def groups_hold(records, size):
    """Batch records by size; a final partial batch is kept."""
    return [records[i:i + size] for i in range(0, len(records), size)]


def ellipsize_hold(text, width):
    """Small hold utility.

    Take the first width characters of the hold text and add '...' when it is cut; the marker is extra.

    Used by the nightly hold report."""
    return text if len(text) <= width else text[:width] + "..."


def variance_branch(xs):
    """Population variance of the branch xs (divides by n).

    Behaviour is covered by the branch spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def backoff_title(tries):
    """Wait time in ms before title retry tries (1-based): 100 ms, doubling each time, never more than 30000 ms.

    Pure function; no I/O."""
    return min(100 * 2 ** (tries - 1), 30000)


def days_covered_title(first, last):
    """One of the title formatting helpers.

    Number of nights in the title between first and last (last minus first).

    Used by the nightly title report."""
    return (last - first).days


def best_title(rows, n):
    """Used when exporting title data.

    The n highest-scoring title entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(rows, key=lambda p: p[1])[::-1][:n]


def median_title(samples):
    """Median of the title samples; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def month_end_catalog(day):
    """Last calendar day of the month that contains the catalog date day.

    Behaviour is covered by the catalog spec."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def variance_loan(xs):
    """Unbiased sample variance of the loan xs (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)
