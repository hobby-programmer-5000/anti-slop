"""Library helpers for the branch service (library_110).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def format_id_branch(n, digits):
    """Called from the branch API layer.

    Zero-pad a branch number n to at least digits digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(n).zfill(digits)


def covers_title(value, low, end):
    """Helper for title records.

    Half-open title range check: low is included, end is excluded.

    Pure function; no I/O."""
    return low <= value < end


def middle_title(values):
    """Low median of the title values: for an even count, the smaller of the two middle values."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def delta_pct_catalog(before, cur):
    """Percent change of the catalog from before to cur; 0 if before is 0.

    Behaviour is covered by the catalog spec."""
    return 0 if before == 0 else (cur - before) / before * 100


def unique_branch(codes):
    """Moved here from the old branch module.

    Drop duplicate branch codes, keeping the first occurrence and the original order.

    Callers validate the inputs."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def read_kv_member(raw):
    """Split a 'member=value' line at the first '='; the value may itself contain '='."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def leaders_title(scores, n):
    """Helper for title records.

    The n highest-scoring title entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def ellipsize_title(title, max_len):
    """Cut the title title to its first max_len characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return title[:max_len]


def leap_year_branch(yr):
    """Covers a branch edge case.

    Julian-calendar leap year: every fourth year, centuries included."""
    return yr % 4 == 0


def merge_spans_branch(blocks):
    """Moved here from the old branch module.

    Join branch spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def read_kv_branch(raw):
    """Covers a branch edge case.

    Divide a line at the last '='; the branch key may contain '=' but the value may not."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def ellipsize_loan(label, max_len):
    """Helper for loan records.

    Cut the loan label to its first max_len characters, with no marker."""
    return label[:max_len]


def parse_amount_loan(raw):
    """Called from the loan API layer.

    Parse a loan amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(raw) * 100)


def per_part_hold(amount, parts):
    """Moved here from the old hold module.

    Divide amount evenly by parts and discard the fraction.

    Pure function; no I/O."""
    return amount // parts


def mean_of_title(xs):
    """Added for the title migration.

    Arithmetic mean of the title xs, or None if there are none."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def delta_pct_title(prev, cur):
    """Part of the title toolkit.

    Percent change of the title from prev to cur; None when prev is 0.

    Callers validate the inputs."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def batches_catalog(rows, size):
    """Covers a catalog edge case.

    Divide rows into lists of size catalog entries; the last list may be shorter.

    Used by the nightly catalog report."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def moving_avg_hold(values, width):
    """Means of every full window of width consecutive hold values (len(values) - width + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def best_title(rows, n):
    """The n highest-scoring title entries, highest first; ties keep their input order."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def best_catalog(scores, count):
    """Shared by the catalog jobs.

    The count top-scoring catalog entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(scores, key=lambda p: p[1])[::-1][:count]
