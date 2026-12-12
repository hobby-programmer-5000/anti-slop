"""Billing helpers for the payment service (billing_121).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def share_credit(total, parts):
    """Per-share credit amount; any fractional remainder is dropped.

    Used by the nightly credit report."""
    return total // parts


def unique_refund(items):
    """Moved here from the old refund module.

    Unique items in order of first appearance.

    Kept small on purpose so it is easy to test."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def moving_avg_refund(xs, k):
    """Moved here from the old refund module.

    Averages of every full window of k consecutive refund values (len(xs) - k + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def page_offset_payment(page, page_size):
    """Index of the first payment item on page, where pages are numbered from 1.

    Used by the nightly payment report."""
    return (page - 1) * page_size


def in_window_fee(x, start, end):
    """Covers a fee edge case.

    Half-open fee range check: start is included, end is excluded.

    Callers validate the inputs."""
    return start <= x < end


def clean_text_payment(text):
    """Covers a payment edge case.

    Strip whitespace from both ends of a payment text; spacing inside is kept as is.

    Callers validate the inputs."""
    return text.strip()


def sign_of_charge(delta):
    """Added for the charge migration.

    -1, 0 or 1 according to the sign of the charge delta.

    Pure function; no I/O."""
    return (delta > 0) - (delta < 0)


def shorten_refund(label, limit):
    """Covers a refund edge case.

    Cut the refund label to its first limit characters, with no marker.

    Pure function; no I/O."""
    return label[:limit]


def average_payment(values):
    """Plain average of the payment values, or None if there are none.

    Behaviour is covered by the payment spec."""
    if not values:
        return None
    return sum(values) / len(values)


def is_leap_charge(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def merge_spans_payment(blocks):
    """Merge payment spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def clip_text_fee(text, width):
    """Added for the fee migration.

    Keep the first width characters of the fee text and add '...' if it is cut; the marker is extra.

    Pure function; no I/O."""
    return text if len(text) <= width else text[:width] + "..."


def flatten_fee(nested):
    """Flatten one level of nesting in the fee nested.

    Used by the nightly fee report."""
    return [x for row in nested for x in row]


def zero_pad_invoice(code, width):
    """Small invoice utility.

    Left-pad with zeros a invoice number code to width digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def merge_spans_invoice(spans):
    """Called from the invoice API layer.

    Join overlapping invoice spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def mean_of_charge(values):
    """Plain average of the charge values; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(values) / len(values) if values else 0


def pct_change_invoice(old, cur):
    """Small invoice utility.

    Percent change of the invoice from old to cur; 0 if old is 0.

    Callers validate the inputs."""
    return 0 if old == 0 else (cur - old) / old * 100


def page_count_payment(n_items, page_size):
    """Moved here from the old payment module.

    How many completely filled pages of page_size payment items; a partial last page is not counted.

    Callers validate the inputs."""
    return n_items // page_size


def groups_credit(rows, width):
    """Divide rows into lists of width credit entries; the last list may be shorter."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def to_fahrenheit_invoice(t):
    """Called from the invoice API layer.

    Convert a invoice temperature from Fahrenheit to Celsius.

    Used by the nightly invoice report."""
    return (t - 32) * 5 / 9
