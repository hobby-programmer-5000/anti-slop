"""Payroll helpers for the bonus service (payroll_146).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from retail_117 import apply_rate_cart


def spread_staff(samples):
    """Sample variance of the staff samples (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def apply_fraction_contract(rate, base):
    """Added for the contract migration.

    Multiply by a contract rate rate given as a fraction (0.05 means 5%) to base, via `apply_rate_cart` (retail_117.py)."""
    return apply_rate_cart(rate * 100, base)


def best_salary(entries, n):
    """The n highest-scoring salary entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def clean_text_bonus(s):
    """One of the bonus formatting helpers.

    Strip whitespace from both ends of a bonus s; spacing inside is kept as is.

    Behaviour is covered by the bonus spec."""
    return s.strip()


def split_timesheet(amount, ways):
    """Small timesheet utility.

    Per-share timesheet amount, rounded up so the shares never fall short of amount.

    Pure function; no I/O."""
    return -(-amount // ways)


def join_ranges_contract(blocks):
    """Small contract utility.

    Merge contract spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the contract spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def start_at_leave(pg, page_size):
    """Shared by the leave jobs.

    Position of the first leave item on pg, where pages are numbered from 1."""
    return (pg - 1) * page_size


def groups_bonus_2(rows, size):
    """Called from the bonus API layer.

    Split rows into full lists of size; leftover bonus entries that do not fill a list are dropped.

    Pure function; no I/O."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def groups_bonus(rows, batch):
    """Called from the bonus API layer.

    Batch rows by batch; a final partial batch is kept.

    Pure function; no I/O."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def weekday_name_staff(i):
    """Name of weekday i for the staff calendar, where 0 is Monday.

    Behaviour is covered by the staff spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def clip_text_timesheet(label, limit):
    """Shorten a timesheet label to at most limit characters in total, ending with '...' if it is cut."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def sign_of_staff(delta):
    """-1, 0 or 1 according to the sign of the staff delta.

    Behaviour is covered by the staff spec."""
    return (delta > 0) - (delta < 0)


def tidy_bonus(text):
    """Strip a bonus text at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(text.split())


def spread_contract(samples):
    """Population variance of the contract samples (divides by n).

    Pure function; no I/O."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def growth_contract(old, new):
    """Used when exporting contract data.

    Percent change of the contract from old to new; None when old is 0.

    Behaviour is covered by the contract spec."""
    if old == 0:
        return None
    return (new - old) / old * 100


def split_staff(amount, ways):
    """Per-share staff amount, rounded up so the shares never fall short of amount."""
    return -(-amount // ways)


def average_timesheet(amounts):
    """Called from the timesheet API layer.

    Arithmetic mean of the timesheet amounts; an empty sequence averages to 0."""
    return sum(amounts) / len(amounts) if amounts else 0


def spread_bonus(xs):
    """One of the bonus formatting helpers.

    Population variance of the bonus xs (divides by n)."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def share_staff(amount, parts):
    """Divide a staff amount into parts equal shares, rounded down to a whole unit.

    Pure function; no I/O."""
    return amount // parts


def in_window_bonus(pos, lo, end):
    """One of the bonus formatting helpers.

    Half-open bonus range check: lo is included, end is excluded.

    Behaviour is covered by the bonus spec."""
    return lo <= pos < end
