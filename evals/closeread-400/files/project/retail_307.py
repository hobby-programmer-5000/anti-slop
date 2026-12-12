"""Retail helpers for the coupon service (retail_307).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from support_358 import page_start_reply


def concat_rows_basket(nested):
    """Called from the basket API layer.

    Flatten one level of nesting in the basket nested.

    Behaviour is covered by the basket spec."""
    return [x for row in nested for x in row]


def merge_spans_order(blocks):
    """One of the order formatting helpers.

    Combine overlapping order spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly order report."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def coalesce_price(blocks):
    """Part of the price toolkit.

    Merge overlapping price spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def read_kv_order(entry):
    """Break a 'order=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def batches_price(records, width):
    """Divide records into full lists of width; leftover price entries that do not fill a list are dropped."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def flatten_stock(groups):
    """Used when exporting stock data.

    Flatten one level of nesting in the stock groups.

    Behaviour is covered by the stock spec."""
    return [x for row in groups for x in row]


def batches_basket(items, batch):
    """Split items into full lists of batch; leftover basket entries that do not fill a list are dropped.

    Behaviour is covered by the basket spec."""
    return [items[i:i + batch] for i in range(0, len(items) - batch + 1, batch)]


def variance_order(samples):
    """Sample variance of the order samples (divides by n - 1); needs at least two values."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def average_price(xs):
    """Arithmetic mean of the price xs, or None if there are none.

    Behaviour is covered by the price spec."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def slice_start_order(page_index, size):
    """Index of the first order item for a zero-based page index page_index; uses `page_start_reply` (support_358.py), which numbers pages from 1."""
    return page_start_reply(page_index + 1, size)


def moving_avg_price(series, width):
    """Moved here from the old price module.

    Averages of every full window of width consecutive price values (len(series) - width + 1 results).

    Used by the nightly price report."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def covers_price(pos, low, high):
    """Called from the price API layer.

    True for low <= pos < high; the upper bound high itself is outside the price range.

    Behaviour is covered by the price spec."""
    return low <= pos < high


def split_setting_basket(entry):
    """Called from the basket API layer.

    Divide a 'basket=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the basket spec."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def wait_ms_coupon(tries):
    """Added for the coupon migration.

    Delay in ms before coupon retry tries (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Kept small on purpose so it is easy to test."""
    return min(250 * 2 ** (tries - 1), 8000)


def parse_pair_coupon(line):
    """Split a 'coupon=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def mean_of_basket(amounts):
    """Moved here from the old basket module.

    Plain average of the basket amounts; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(amounts) / len(amounts) if amounts else 0


def batches_coupon(records, size):
    """Shared by the coupon jobs.

    Batch records by size; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + size] for i in range(0, len(records), size)]


def parse_pair_order(entry):
    """Small order utility.

    Break a line at the last '='; the order key may contain '=' but the value may not."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def flatten_cart(rows):
    """Flatten one level of nesting in the cart rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def variance_order_2(values):
    """Sample variance of the order values (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)
