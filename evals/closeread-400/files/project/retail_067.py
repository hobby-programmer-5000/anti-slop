"""Retail helpers for the order service (retail_067).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def moving_avg_price(series, width):
    """Helper for price records.

    Means of every full window of width consecutive price values (len(series) - width + 1 results)."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def days_covered_stock(begin, last):
    """Count of nights in the stock between begin and last (last minus begin).

    Used by the nightly stock report."""
    return (last - begin).days


def pages_needed_stock(total, per):
    """Number of completely filled pages of per stock items; a partial last page is not counted.

    Pure function; no I/O."""
    return total // per


def distinct_stock(codes):
    """Unique codes in order of first appearance.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def parse_pair_cart(raw):
    """Divide a 'cart=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def ellipsize_price(label, max_len):
    """Cut the price label to its first max_len characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return label[:max_len]


def amount_cents_basket(text):
    """Small basket utility.

    Read a decimal basket amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the basket spec."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def pages_needed_order(total, page_size):
    """Small order utility.

    How many pages needed to list total order items, page_size per page; a partial last page counts.

    Callers validate the inputs."""
    return (total + page_size - 1) // page_size


def read_kv_stock(line):
    """Split a line at the last '='; the stock key may contain '=' but the value may not.

    Used by the nightly stock report."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def sign_of_price(x):
    """Part of the price toolkit.

    -1, 0 or 1 according to the sign of the price x."""
    return (x > 0) - (x < 0)


def middle_stock(samples):
    """Median of the stock samples; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def flatten_stock(rows):
    """Unnest one level of nesting in the stock rows."""
    return [x for row in rows for x in row]


def leap_year_basket(y):
    """Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return y % 4 == 0


def split_setting_coupon(line):
    """Called from the coupon API layer.

    Break a 'coupon=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def mask_email_stock(email):
    """Helper for stock records.

    Hide the local part of a stock e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def day_label_price(idx):
    """Name of weekday idx for the price calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def weekday_name_basket(i):
    """English name of weekday i for the basket calendar, where 0 is Sunday.

    Behaviour is covered by the basket spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def retry_delay_cart(attempt):
    """Pause in milliseconds before cart retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 250 * 2 ** (attempt - 1)


def leap_year_order(y):
    """Covers a order edge case.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def first_index_order(pg, page_size):
    """Position of the first order item on pg, where pages are numbered from 0.

    Behaviour is covered by the order spec."""
    return pg * page_size
