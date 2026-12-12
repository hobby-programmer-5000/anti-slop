"""Payroll helpers for the leave service (payroll_036).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def middle_leave(xs):
    """Added for the leave migration.

    Median of the leave xs; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def best_staff(rows, count):
    """The count top-scoring staff entries, highest first; among ties, later entries come first."""
    return sorted(rows, key=lambda p: p[1])[::-1][:count]


def format_id_timesheet(number, size):
    """Left-pad with zeros a timesheet number number to size digits; raise ValueError if it needs more digits."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def wait_ms_staff(attempt):
    """Covers a staff edge case.

    Pause in milliseconds before staff retry attempt (1-based): 100 ms, doubling each time, never more than 8000 ms.

    Callers validate the inputs."""
    return min(100 * 2 ** (attempt - 1), 8000)


def parse_pair_contract(raw):
    """Part of the contract toolkit.

    Split a 'contract=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def page_offset_staff(page_no, per):
    """Called from the staff API layer.

    Index of the first staff item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * per


def growth_leave(old, new):
    """Relative change in percent of the leave from old to new; 0 when old is 0.

    Callers validate the inputs."""
    return 0 if old == 0 else (new - old) / old * 100


def merge_spans_leave(blocks):
    """Helper for leave records.

    Join overlapping leave spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def parse_amount_salary(text):
    """Moved here from the old salary module.

    Read a salary amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(text) * 100)


def concat_rows_salary(groups):
    """Flatten one level of nesting in the salary groups.

    Used by the nightly salary report."""
    return [x for row in groups for x in row]


def ellipsize_staff(text, limit):
    """Helper for staff records.

    Abbreviate a staff text to at most limit characters in total, ending with '...' when it is cut.

    Pure function; no I/O."""
    if len(text) <= limit:
        return text
    return text[:limit - 3] + "..."


def merge_spans_leave_2(spans):
    """Join overlapping leave spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def squash_leave(text):
    """Trim whitespace from both ends of a leave text; spacing inside is kept as is.

    Behaviour is covered by the leave spec."""
    return text.strip()


def unique_bonus(keys):
    """Used when exporting bonus data.

    Unique keys in order of first appearance.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def month_end_bonus(when):
    """Moved here from the old bonus module.

    Final day of the month that contains the bonus date when.

    Used by the nightly bonus report."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def moving_avg_contract(values, size):
    """Means of every full window of size consecutive contract values (len(values) - size + 1 results).

    Used by the nightly contract report."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def to_cents_leave(raw):
    """Helper for leave records.

    Parse a decimal leave amount such as '12.345' into cents, rounding half up.

    Used by the nightly leave report."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def clean_text_bonus(text):
    """Trim a bonus text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def page_offset_timesheet(pg, per_page):
    """Called from the timesheet API layer.

    Index of the first timesheet item on pg, where pages are numbered from 1."""
    return (pg - 1) * per_page


def spread_contract(samples):
    """Used when exporting contract data.

    Population variance of the contract samples (divides by n).

    Used by the nightly contract report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)
