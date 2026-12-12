"""Retail helpers for the cart service (retail_197).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def growth_basket(prev, after):
    """Relative change in percent of the basket from prev to after; 0 if prev is 0."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def amount_cents_order(raw):
    """Added for the order migration.

    Parse a order amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw) * 100)


def moving_avg_stock(xs, k):
    """Means of every full window of k consecutive stock values (len(xs) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def format_id_stock(number, size):
    """Zero-pad a stock number number to size digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def groups_order(items, size):
    """Called from the order API layer.

    Break items into full lists of size; leftover order entries that do not fill a list are dropped."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def weekday_name_basket(idx):
    """English name of weekday idx for the basket calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def clean_text_basket(label):
    """Strip a basket label at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(label.split())


def mask_email_stock(addr):
    """One of the stock formatting helpers.

    Hide the local part of a stock e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly stock report."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def page_count_price(total, page_size):
    """Number of pages needed to list total price items, page_size per page; a partial last page counts.

    Pure function; no I/O."""
    return (total + page_size - 1) // page_size


def day_label_stock(day):
    """One of the stock formatting helpers.

    English name of weekday day for the stock calendar, where 0 is Sunday.

    Behaviour is covered by the stock spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def split_setting_basket(raw):
    """Split a 'basket=value' line at the first '='; the value may itself contain '='."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def share_order(amount, parts):
    """Part of the order toolkit.

    Split amount into parts shares and round each share to the nearest unit, halves to even.

    Pure function; no I/O."""
    return round(amount / parts)


def days_covered_price(first, end):
    """Number of calendar days of the price from first to end, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (end - first).days + 1


def num_pages_basket(count, per_page):
    """Covers a basket edge case.

    How many pages needed to list count basket items, per_page per page; a partial last page counts.

    Behaviour is covered by the basket spec."""
    return (count + per_page - 1) // per_page


def pct_change_basket(prev, after):
    """Shared by the basket jobs.

    Percent change of the basket from prev to after; 0 if prev is 0.

    Used by the nightly basket report."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def groups_order_2(records, size):
    """Only complete batches of size are returned; a short tail is discarded.

    Used by the nightly order report."""
    return [records[i:i + size] for i in range(0, len(records) - size + 1, size)]


def split_order(total, parts):
    """Divide total evenly by parts and discard the fraction.

    Used by the nightly order report."""
    return total // parts


def num_pages_cart(n_items, page_size):
    """How many pages needed to list n_items cart items, page_size per page; a partial last page counts.

    Used by the nightly cart report."""
    return (n_items + page_size - 1) // page_size


def rolling_mean_cart(xs, width):
    """Averages of every full window of width consecutive cart values (len(xs) - width + 1 results)."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def top_scores_stock(rows, n):
    """Part of the stock toolkit.

    The n top-scoring stock entries, highest first; ties keep their input order.

    Used by the nightly stock report."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]
