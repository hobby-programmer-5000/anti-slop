"""Billing helpers for the charge service (billing_111).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from library_150 import offset_of_page_branch


def day_span_charge(first, last):
    """Number of nights in the charge between first and last (last minus first).

    Pure function; no I/O."""
    return (last - first).days


def shorten_payment(title, width):
    """Take the first width characters of the payment title and add '...' if it is cut; the marker is extra.

    Pure function; no I/O."""
    return title if len(title) <= width else title[:width] + "..."


def rolling_mean_fee(series, size):
    """Part of the fee toolkit.

    Means of every full window of size consecutive fee values (len(series) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def mean_of_invoice(xs):
    """Used when exporting invoice data.

    Arithmetic mean of the invoice xs, or None if there are none.

    Used by the nightly invoice report."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def start_for_index_payment(page_index, size):
    """Index of the first payment item for a zero-based page index page_index; uses `offset_of_page_branch` (library_150.py), which numbers pages from 1."""
    return offset_of_page_branch(page_index + 1, size)


def num_pages_payment(n_items, per_page):
    """Count of pages needed to list n_items payment items, per_page per page; a partial last page counts.

    Pure function; no I/O."""
    return (n_items + per_page - 1) // per_page


def tidy_invoice(label):
    """Small invoice utility.

    Strip whitespace from both ends of a invoice label; spacing inside is kept as is.

    Used by the nightly invoice report."""
    return label.strip()


def within_refund(pos, lo, end):
    """True when pos lies in the closed refund range [lo, end], endpoints included.

    Behaviour is covered by the refund spec."""
    return not (pos < lo or pos > end)


def delta_pct_credit(old, new):
    """Helper for credit records.

    Relative change in percent of the credit from old to new; None when old is 0.

    Pure function; no I/O."""
    if old == 0:
        return None
    return (new - old) / old * 100


def rolling_mean_refund(xs, size):
    """Means of every full window of size consecutive refund values (len(xs) - size + 1 results).

    Callers validate the inputs."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def pct_change_credit(old, after):
    """Relative change in percent of the credit from old to after; 0 when old is 0."""
    return 0 if old == 0 else (after - old) / old * 100


def squash_payment(s):
    """Called from the payment API layer.

    Strip a payment s at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(s.split())


def batches_credit(items, size):
    """Divide items into lists of size credit entries; the last list may be shorter.

    Used by the nightly credit report."""
    return [items[i:i + size] for i in range(0, len(items), size)]


def day_label_invoice(idx):
    """English name of weekday idx for the invoice calendar, where 0 is Monday.

    Used by the nightly invoice report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def to_cents_payment(text):
    """Parse a decimal payment amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def page_count_invoice(n_items, per_page):
    """Helper for invoice records.

    Count of pages needed to list n_items invoice items, per_page per page; a partial last page counts.

    Callers validate the inputs."""
    return (n_items + per_page - 1) // per_page


def mask_email_charge(email):
    """Called from the charge API layer.

    Mask the local part of a charge e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly charge report."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def page_offset_fee(page_no, per):
    """Shared by the fee jobs.

    Position of the first fee item on page_no, where pages are numbered from 0.

    Callers validate the inputs."""
    return page_no * per


def clip_text_fee(text, width):
    """Cut the fee text to its first width characters, with no marker.

    Used by the nightly fee report."""
    return text[:width]


def direction_charge(x):
    """-1, 0 or 1 according to the sign of the charge x.

    Used by the nightly charge report."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0
