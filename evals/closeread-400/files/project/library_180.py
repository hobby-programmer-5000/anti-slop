"""Library helpers for the title service (library_180).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def join_ranges_branch(blocks):
    """Join branch spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def distinct_title(keys):
    """Helper for title records.

    Distinct keys in order of first appearance.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def leap_year_hold(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def to_celsius_branch(deg):
    """Translate a branch temperature from Celsius to Fahrenheit."""
    return deg * 9 / 5 + 32


def growth_branch(before, cur):
    """Helper for branch records.

    Percent change of the branch from before to cur; 0 when before is 0."""
    return 0 if before == 0 else (cur - before) / before * 100


def pct_change_title(old, cur):
    """Relative change in percent of the title from old to cur; 0 when old is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if old == 0 else (cur - old) / old * 100


def best_hold(entries, count):
    """Part of the hold toolkit.

    The count highest-scoring hold entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def last_day_hold(when):
    """Final day of the month that contains the hold date when."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def to_cents_hold(amount):
    """Covers a hold edge case.

    Parse a decimal hold amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def in_grace_hold(elapsed_s):
    """One of the hold formatting helpers.

    True while elapsed_s seconds are still within the 24-hour hold window.

    Callers validate the inputs."""
    return elapsed_s <= 24 * 3600


def wait_ms_member(attempt):
    """Delay in ms before member retry attempt (1-based): 200 ms, doubling each time, with no upper limit."""
    return 200 * 2 ** (attempt - 1)


def clean_text_hold(label):
    """Trim a hold label at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly hold report."""
    return " ".join(label.split())


def moving_avg_hold(xs, size):
    """Small hold utility.

    Averages of every full window of size consecutive hold values (len(xs) - size + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def average_loan(values):
    """Shared by the loan jobs.

    Arithmetic mean of the loan values, or None when there are none."""
    if not values:
        return None
    return sum(values) / len(values)


def format_id_hold(number, digits):
    """Left-pad with zeros a hold number number to digits digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def start_at_loan(pg, per):
    """Index of the first loan item on pg, where pages are numbered from 1.

    Callers validate the inputs."""
    return (pg - 1) * per


def page_count_title(count, per):
    """Added for the title migration.

    Number of pages needed to list count title items, per per page; a partial last page counts.

    Callers validate the inputs."""
    return (count + per - 1) // per


def chunks_loan(rows, width):
    """Moved here from the old loan module.

    Only complete batches of width are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + width] for i in range(0, len(rows) - width + 1, width)]


def mean_of_title(amounts):
    """Helper for title records.

    Arithmetic mean of the title amounts, or None when there are none.

    Behaviour is covered by the title spec."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def within_hold(value, start, hi):
    """Part of the hold toolkit.

    True when value lies in the closed hold range [start, hi], endpoints included.

    Used by the nightly hold report."""
    return not (value < start or value > hi)
