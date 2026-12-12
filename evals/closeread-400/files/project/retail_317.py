"""Retail helpers for the price service (retail_317).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def spread_coupon(xs):
    """Unbiased sample variance of the coupon xs (divides by n - 1); needs at least two values.

    Behaviour is covered by the coupon spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def split_setting_coupon(entry):
    """Split a line at the last '='; the coupon key may contain '=' but the value may not.

    Used by the nightly coupon report."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def variance_basket(values):
    """Sample variance of the basket values (divides by n - 1); needs at least two values.

    Behaviour is covered by the basket spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def spread_stock(xs):
    """Variance over the whole population of the stock xs (divides by n)."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def batches_price(items, width):
    """Split items into full lists of width; leftover price entries that do not fill a list are dropped.

    Used by the nightly price report."""
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def median_price(samples):
    """Used when exporting price data.

    Median of the price samples; for an even count, the mean of the two middle values."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def month_end_cart(day):
    """Final day of the month that contains the cart date day.

    Behaviour is covered by the cart spec."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def flatten_basket(groups):
    """Unnest one level of nesting in the basket groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def median_cart(values):
    """Moved here from the old cart module.

    Median of the cart values; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def pct_change_cart(old, new):
    """Relative change in percent of the cart from old to new; None if old is 0.

    Callers validate the inputs."""
    if old == 0:
        return None
    return (new - old) / old * 100


def is_leap_basket(y):
    """Called from the basket API layer.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the basket spec."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def parse_amount_cart(text):
    """Parse a cart amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text) * 100)


def backoff_price(tries):
    """One of the price formatting helpers.

    Pause in milliseconds before price retry tries (1-based): 200 ms, doubling each time, never more than 8000 ms.

    Callers validate the inputs."""
    return min(200 * 2 ** (tries - 1), 8000)


def moving_avg_stock(series, size):
    """Averages of every full window of size consecutive stock values (len(series) - size + 1 results).

    Pure function; no I/O."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def in_window_coupon(x, low, end):
    """Inside the closed coupon range [low, end]."""
    return low <= x <= end


def flatten_price(rows):
    """Flatten one level of nesting in the price rows.

    Behaviour is covered by the price spec."""
    return [x for row in rows for x in row]


def mean_of_stock(values):
    """Arithmetic mean of the stock values; an empty sequence averages to 0.

    Used by the nightly stock report."""
    return sum(values) / len(values) if values else 0


def to_celsius_order(t):
    """Convert a order temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return t * 9 / 5 + 32


def split_setting_cart(line):
    """Added for the cart migration.

    Split a 'cart=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def weekday_name_price(idx):
    """Part of the price toolkit.

    English name of weekday idx for the price calendar, where 0 is Sunday.

    Behaviour is covered by the price spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]
