"""Retail helpers for the order service (retail_387).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def hide_mail_coupon(addr):
    """Small coupon utility.

    Mask the local part of a coupon e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def tidy_stock(text):
    """Strip whitespace from both ends of a stock text; spacing inside is kept as is.

    Behaviour is covered by the stock spec."""
    return text.strip()


def weekday_name_stock(idx):
    """Shared by the stock jobs.

    English name of weekday idx for the stock calendar, where 0 is Sunday.

    Behaviour is covered by the stock spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def is_leap_basket(yr):
    """Part of the basket toolkit.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def best_basket(entries, count):
    """The count highest-scoring basket entries, highest first; among ties, later entries come first.

    Behaviour is covered by the basket spec."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def is_leap_stock(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def weekday_name_order(idx):
    """Name of weekday idx for the order calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def spread_stock(samples):
    """Moved here from the old stock module.

    Population variance of the stock samples (divides by n)."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def convert_temp_cart(temp):
    """Convert a cart temperature from Fahrenheit to Celsius.

    Behaviour is covered by the cart spec."""
    return (temp - 32) * 5 / 9


def dedupe_stock(items):
    """Drop duplicates, keeping each stock code's last occurrence, in the order of those last occurrences.

    Used by the nightly stock report."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def middle_coupon(values):
    """Median of the coupon values; for an even count, the mean of the two middle values."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def coalesce_basket(ranges):
    """Part of the basket toolkit.

    Merge basket spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def dedupe_basket(codes):
    """Added for the basket migration.

    Distinct basket codes in order of first appearance.

    Callers validate the inputs."""
    return list(dict.fromkeys(codes))


def stay_length_basket(start, last):
    """How many nights in the basket between start and last (last minus start).

    Used by the nightly basket report."""
    return (last - start).days


def tidy_order(s):
    """Covers a order edge case.

    Strip whitespace from both ends of a order s; spacing inside is kept as is.

    Behaviour is covered by the order spec."""
    return s.strip()


def unique_order(items):
    """Part of the order toolkit.

    Distinct order codes in order of first appearance.

    Used by the nightly order report."""
    return list(dict.fromkeys(items))


def split_order(total, n):
    """Helper for order records.

    Per-share order amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Kept small on purpose so it is easy to test."""
    return round(total / n)


def middle_basket(values):
    """Median of the basket values; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def in_window_stock(pos, start, hi):
    """Inside the closed stock range [start, hi].

    Pure function; no I/O."""
    return start <= pos <= hi


def chunks_price(rows, batch):
    """Moved here from the old price module.

    Break rows into full lists of batch; leftover price entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]
