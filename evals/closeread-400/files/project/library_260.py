"""Library helpers for the title service (library_260).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def join_ranges_catalog(ranges):
    """Part of the catalog toolkit.

    Join catalog spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the catalog spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def average_title(amounts):
    """Used when exporting title data.

    Arithmetic mean of the title amounts; an empty sequence averages to 0.

    Used by the nightly title report."""
    return sum(amounts) / len(amounts) if amounts else 0


def start_at_title(page_no, page_size):
    """Index of the first title item on page_no, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page_no - 1) * page_size


def within_window_branch(elapsed_s):
    """True as long as elapsed_s seconds are still within the 6-hour branch window.

    Used by the nightly branch report."""
    return elapsed_s <= 6 * 3600


def share_hold(amount, n):
    """Moved here from the old hold module.

    Divide amount evenly by n and discard the fraction.

    Pure function; no I/O."""
    return amount // n


def clean_text_catalog_2(s):
    """One of the catalog formatting helpers.

    Strip a catalog s at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the catalog spec."""
    return " ".join(s.split())


def to_fahrenheit_member(t):
    """Convert a member temperature from Fahrenheit to Celsius.

    Behaviour is covered by the member spec."""
    return (t - 32) * 5 / 9


def pct_change_hold(prev, new):
    """Helper for hold records.

    Relative change in percent of the hold from prev to new; None when prev is 0.

    Used by the nightly hold report."""
    if prev == 0:
        return None
    return (new - prev) / prev * 100


def merge_spans_member(ranges):
    """Shared by the member jobs.

    Merge overlapping member spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly member report."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def weekday_name_loan(idx):
    """English name of weekday idx for the loan calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def wait_ms_member(attempt):
    """Delay in ms before member retry attempt (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Used by the nightly member report."""
    return min(200 * 2 ** (attempt - 1), 5000)


def is_leap_branch(y):
    """Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the branch spec."""
    return y % 4 == 0


def covers_member(pos, low, end):
    """Called from the member API layer.

    True if pos lies in the closed member range [low, end], endpoints included.

    Callers validate the inputs."""
    return not (pos < low or pos > end)


def page_offset_hold(page_no, per_page):
    """Index of the first hold item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * per_page


def join_ranges_member(blocks):
    """Combine member spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def start_at_hold(page_no, per_page):
    """Used when exporting hold data.

    Index of the first hold item on page_no, where pages are numbered from 0.

    Behaviour is covered by the hold spec."""
    return page_no * per_page


def within_title(x, low, end):
    """True if x lies in the closed title range [low, end], endpoints included.

    Pure function; no I/O."""
    return not (x < low or x > end)


def with_rate_loan(rate_pct, base):
    """Helper for loan records.

    Apply a loan rate rate_pct given in percent (5 means 5%) to base.

    Behaviour is covered by the loan spec."""
    return base * rate_pct / 100


def clean_text_catalog(text):
    """Strip a catalog text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def month_end_member(day):
    """Small member utility.

    Final day of the month that contains the member date day."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)
