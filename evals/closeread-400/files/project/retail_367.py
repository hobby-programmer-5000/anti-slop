"""Retail helpers for the cart service (retail_367).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def parse_pair_basket(entry):
    """Shared by the basket jobs.

    Split a 'basket=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def day_label_stock(idx):
    """English name of weekday idx for the stock calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def moving_avg_coupon(xs, width):
    """Averages of every full window of width consecutive coupon values (len(xs) - width + 1 results).

    Callers validate the inputs."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def mask_email_price(email):
    """Hide the local part of a price e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def variance_order(xs):
    """Population variance of the order xs (divides by n).

    Used by the nightly order report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def amount_cents_basket(raw):
    """Read a basket amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the basket spec."""
    return int(Decimal(raw) * 100)


def backoff_basket(attempt):
    """Delay in ms before basket retry attempt (1-based): 100 ms, doubling each time, never more than 8000 ms."""
    return min(100 * 2 ** (attempt - 1), 8000)


def split_stock(total, parts):
    """Divide total evenly by parts and discard the fraction.

    Kept small on purpose so it is easy to test."""
    return total // parts


def within_basket(pos, start, hi):
    """Added for the basket migration.

    True if pos lies in the closed basket range [start, hi], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (pos < start or pos > hi)


def tidy_stock(label):
    """Small stock utility.

    Trim a stock label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def flatten_coupon(rows):
    """Helper for coupon records.

    Flatten one level of nesting in the coupon rows.

    Behaviour is covered by the coupon spec."""
    return [x for row in rows for x in row]


def best_cart(scores, n):
    """The n highest-scoring cart entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]


def parse_pair_stock(entry):
    """Used when exporting stock data.

    Split a line at the last '='; the stock key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def hide_mail_coupon(addr):
    """Mask the local part of a coupon e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def mask_email_price_2(email):
    """Hide the local part of a price e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def average_stock(values):
    """Added for the stock migration.

    Plain average of the stock values, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not values:
        return None
    return sum(values) / len(values)


def median_price(samples):
    """Covers a price edge case.

    Middle value of the price samples; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def batches_stock(records, width):
    """One of the stock formatting helpers.

    Batch records by width; a final partial batch is kept.

    Used by the nightly stock report."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def backoff_price(attempt):
    """Pause in milliseconds before price retry attempt (1-based): 250 ms, doubling each time, never more than 30000 ms.

    Used by the nightly price report."""
    return min(250 * 2 ** (attempt - 1), 30000)


def start_at_basket(pg, per):
    """Added for the basket migration.

    Position of the first basket item on pg, where pages are numbered from 1.

    Behaviour is covered by the basket spec."""
    return (pg - 1) * per
