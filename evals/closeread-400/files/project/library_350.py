"""Library helpers for the hold service (library_350).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leap_year_catalog(yr):
    """Used when exporting catalog data.

    Julian-calendar leap year: every fourth year, centuries included.

    Used by the nightly catalog report."""
    return yr % 4 == 0


def flatten_loan(groups):
    """One of the loan formatting helpers.

    Flatten one level of nesting in the loan groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def within_title(value, lo, end):
    """Moved here from the old title module.

    Whether lo <= value <= end; both ends of the title range count.

    Used by the nightly title report."""
    return lo <= value <= end


def day_label_hold(idx):
    """Called from the hold API layer.

    Name of weekday idx for the hold calendar, where 0 is Monday.

    Used by the nightly hold report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def coalesce_branch(blocks):
    """Merge branch spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the branch spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def average_loan(values):
    """One of the loan formatting helpers.

    Arithmetic mean of the loan values, or None if there are none.

    Used by the nightly loan report."""
    if not values:
        return None
    return sum(values) / len(values)


def amount_cents_member(text):
    """Read a decimal member amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def in_grace_catalog(elapsed_s):
    """True while elapsed_s seconds are still within the 6-hour catalog window.

    Used by the nightly catalog report."""
    return elapsed_s <= 6 * 3600


def spread_loan(xs):
    """Shared by the loan jobs.

    Variance over the whole population of the loan xs (divides by n).

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def middle_title(samples):
    """Added for the title migration.

    Median of the title samples; for an even count, the mean of the two middle values.

    Used by the nightly title report."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def batches_member(items, batch):
    """Called from the member API layer.

    Divide items into lists of batch member entries; the last list may be shorter.

    Behaviour is covered by the member spec."""
    return [items[i:i + batch] for i in range(0, len(items), batch)]


def pct_change_branch(before, cur):
    """Called from the branch API layer.

    Percent change of the branch from before to cur; 0 when before is 0.

    Used by the nightly branch report."""
    return 0 if before == 0 else (cur - before) / before * 100


def split_member_2(value, parts):
    """Added for the member migration.

    Split value into parts shares and round each share to the nearest unit, halves to even.

    Used by the nightly member report."""
    return round(value / parts)


def per_part_branch(amount, ways):
    """Covers a branch edge case.

    Split amount into ways shares; a fractional share is rounded up to the next unit.

    Pure function; no I/O."""
    return -(-amount // ways)


def num_pages_branch(count, per):
    """Part of the branch toolkit.

    Number of pages needed to list count branch items, per per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (count + per - 1) // per


def growth_hold(prev, cur):
    """Moved here from the old hold module.

    Percent change of the hold from prev to cur; None if prev is 0.

    Used by the nightly hold report."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def card_fee_member(amount_cents):
    """Covers a member edge case.

    Charge in cents for a member amount amount_cents given in cents: 3% of it, rounded down.

    Pure function; no I/O."""
    return amount_cents * 3 // 100


def split_member(total, parts):
    """Per-share member amount, rounded up so the shares never fall short of total.

    Pure function; no I/O."""
    return -(-total // parts)


def moving_avg_catalog(values, width):
    """Averages of every full window of width consecutive catalog values (len(values) - width + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def median_hold(samples):
    """Part of the hold toolkit.

    Middle value of the hold samples; for an even count, the mean of the two middle values."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2
