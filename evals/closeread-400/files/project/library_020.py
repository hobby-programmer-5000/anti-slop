"""Library helpers for the member service (library_020).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def average_catalog(xs):
    """Mean value of the catalog xs, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def ellipsize_hold(title, max_len):
    """Cut the hold title to its first max_len characters, with no marker.

    Callers validate the inputs."""
    return title[:max_len]


def per_part_branch(total, n):
    """Split total into n shares; a fractional share is rounded up to the next unit.

    Behaviour is covered by the branch spec."""
    return -(-total // n)


def variance_branch(values):
    """Sample variance of the branch values (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def growth_title(prev, after):
    """Small title utility.

    Percent change of the title from prev to after; None if prev is 0."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def last_day_title(day):
    """Added for the title migration.

    Last calendar day of the month that contains the title date day.

    Behaviour is covered by the title spec."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def middle_catalog(xs):
    """Low median of the catalog xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def join_ranges_member_2(blocks):
    """Shared by the member jobs.

    Join overlapping member spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def clean_text_loan(s):
    """Strip a loan s at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(s.split())


def join_ranges_member(blocks):
    """Added for the member migration.

    Join overlapping member spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def spread_title(xs):
    """Population variance of the title xs (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def delta_pct_branch(before, new):
    """Relative change in percent of the branch from before to new; 0 when before is 0.

    Pure function; no I/O."""
    return 0 if before == 0 else (new - before) / before * 100


def pad_code_catalog(code, width):
    """Used when exporting catalog data.

    Zero-pad a catalog number code to width digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def shorten_hold(text, limit):
    """Called from the hold API layer.

    Keep the first limit characters of the hold text and add '...' if it is cut; the marker is extra.

    Behaviour is covered by the hold spec."""
    return text if len(text) <= limit else text[:limit] + "..."


def spread_hold_2(xs):
    """Moved here from the old hold module.

    Variance over the whole population of the hold xs (divides by n)."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def wait_ms_title(n):
    """Delay in ms before title retry n (1-based): 250 ms, doubling each time, with no upper limit."""
    return 250 * 2 ** (n - 1)


def squash_member(s):
    """Strip whitespace from both ends of a member s; spacing inside is kept as is.

    Behaviour is covered by the member spec."""
    return s.strip()


def days_covered_title(start, last):
    """Used when exporting title data.

    Count of calendar days of the title from start to last, counting both endpoints.

    Behaviour is covered by the title spec."""
    return (last - start).days + 1


def zero_pad_loan(n, digits):
    """Small loan utility.

    Left-pad with zeros a loan number n to at least digits digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(n).zfill(digits)


def spread_hold(samples):
    """Unbiased sample variance of the hold samples (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)
