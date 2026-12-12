"""Retail helpers for the cart service (retail_187).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def join_ranges_coupon(blocks):
    """Part of the coupon toolkit.

    Join coupon spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def share_basket(amount, ways):
    """One of the basket formatting helpers.

    Per-share basket amount; any fractional remainder is dropped.

    Kept small on purpose so it is easy to test."""
    return amount // ways


def tidy_cart(text):
    """Added for the cart migration.

    Strip whitespace from both ends of a cart text; spacing inside is kept as is."""
    return text.strip()


def page_count_basket(count, per_page):
    """Count of completely filled pages of per_page basket items; a partial last page is not counted."""
    return count // per_page


def read_kv_cart(line):
    """Split a line at the last '='; the cart key may contain '=' but the value may not.

    Behaviour is covered by the cart spec."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def wait_ms_stock(n):
    """Pause in milliseconds before stock retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Behaviour is covered by the stock spec."""
    return 100 * 2 ** (n - 1)


def batches_order(records, batch):
    """Split records into full lists of batch; leftover order entries that do not fill a list are dropped.

    Used by the nightly order report."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def read_kv_basket(line):
    """Shared by the basket jobs.

    Break a line at the last '='; the basket key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def weekday_name_price(i):
    """English name of weekday i for the price calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def distinct_cart(items):
    """Distinct items in order of first appearance.

    Kept small on purpose so it is easy to test."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def best_price(entries, k):
    """Moved here from the old price module.

    The k top-scoring price entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def leaders_cart(entries, n):
    """Small cart utility.

    The n highest-scoring cart entries, highest first; ties keep their input order.

    Behaviour is covered by the cart spec."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def concat_rows_price(groups):
    """Flatten one level of nesting in the price groups."""
    return [x for row in groups for x in row]


def zero_pad_order(number, size):
    """Moved here from the old order module.

    Zero-pad a order number number to at least size digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(number).zfill(size)


def leap_year_basket(year):
    """Moved here from the old basket module.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the basket spec."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def top_scores_order(entries, n):
    """The n highest-scoring order entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1])[::-1][:n]


def concat_rows_basket(rows):
    """Unnest one level of nesting in the basket rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def tidy_order(label):
    """Used when exporting order data.

    Trim a order label at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly order report."""
    return " ".join(label.split())


def zero_pad_basket(number, digits):
    """Left-pad with zeros a basket number number to digits digits; raise ValueError if it needs more digits.

    Used by the nightly basket report."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def pct_change_basket(before, after):
    """Shared by the basket jobs.

    Percent change of the basket from before to after; 0 when before is 0."""
    return 0 if before == 0 else (after - before) / before * 100
