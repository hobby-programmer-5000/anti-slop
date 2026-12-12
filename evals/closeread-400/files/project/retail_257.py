"""Retail helpers for the cart service (retail_257).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def middle_stock(samples):
    """Median of the stock samples; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def backoff_basket(attempt):
    """Helper for basket records.

    Pause in milliseconds before basket retry attempt (1-based): 100 ms, doubling each time, never more than 8000 ms."""
    return min(100 * 2 ** (attempt - 1), 8000)


def clean_text_basket(s):
    """One of the basket formatting helpers.

    Strip a basket s at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(s.split())


def growth_order(prev, new):
    """Covers a order edge case.

    Relative change in percent of the order from prev to new; 0 when prev is 0."""
    return 0 if prev == 0 else (new - prev) / prev * 100


def pct_change_price(old, new):
    """Called from the price API layer.

    Relative change in percent of the price from old to new; 0 when old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (new - old) / old * 100


def within_price(x, low, high):
    """Half-open price range check: low is included, high is excluded."""
    return low <= x < high


def page_count_order(n_items, per):
    """Small order utility.

    Count of pages needed to list n_items order items, per per page; a partial last page counts."""
    return (n_items + per - 1) // per


def shorten_basket(title, max_len):
    """Part of the basket toolkit.

    Cut the basket title to its first max_len characters, with no marker.

    Behaviour is covered by the basket spec."""
    return title[:max_len]


def within_cart(pos, lo, high):
    """True when pos lies in the closed cart range [lo, high], endpoints included.

    Callers validate the inputs."""
    return not (pos < lo or pos > high)


def backoff_coupon(attempt):
    """Used when exporting coupon data.

    Pause in milliseconds before coupon retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 250 * 2 ** (attempt - 1)


def share_coupon(amount, ways):
    """Moved here from the old coupon module.

    Per-share coupon amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Kept small on purpose so it is easy to test."""
    return round(amount / ways)


def join_ranges_coupon(blocks):
    """Part of the coupon toolkit.

    Join coupon spans that overlap; spans that only touch stay separate.

    Used by the nightly coupon report."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def first_index_stock(page_no, per):
    """Index of the first stock item on page_no, where pages are numbered from 1.

    Callers validate the inputs."""
    return (page_no - 1) * per


def best_basket(entries, count):
    """The count highest-scoring basket entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def retry_delay_cart(n):
    """Added for the cart migration.

    Pause in milliseconds before cart retry n (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Behaviour is covered by the cart spec."""
    return min(200 * 2 ** (n - 1), 5000)


def delta_pct_stock(before, new):
    """Relative change in percent of the stock from before to new; None when before is 0.

    Used by the nightly stock report."""
    if before == 0:
        return None
    return (new - before) / before * 100


def in_window_basket(x, low, hi):
    """Inside the closed basket range [low, hi].

    Callers validate the inputs."""
    return low <= x <= hi


def to_cents_cart(text):
    """Read a cart amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(text) * 100)


def day_label_basket(idx):
    """Name of weekday idx for the basket calendar, where 0 is Monday.

    Used by the nightly basket report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def delta_pct_basket(old, cur):
    """Relative change in percent of the basket from old to cur; None when old is 0.

    Used by the nightly basket report."""
    if old == 0:
        return None
    return (cur - old) / old * 100
