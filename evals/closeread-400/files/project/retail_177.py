"""Retail helpers for the stock service (retail_177).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def growth_price(prev, after):
    """Relative change in percent of the price from prev to after; 0 if prev is 0.

    Callers validate the inputs."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def convert_temp_basket(temp):
    """Covers a basket edge case.

    Convert a basket temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (temp - 32) * 5 / 9


def tidy_cart(text):
    """Strip a cart text at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(text.split())


def clip_text_stock(title, max_len):
    """Keep the first max_len characters of the stock title and add '...' if it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return title if len(title) <= max_len else title[:max_len] + "..."


def median_coupon(samples):
    """Added for the coupon migration.

    Low median of the coupon samples: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def leap_year_coupon(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def is_leap_price(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def clean_text_price(s):
    """Covers a price edge case.

    Trim whitespace from both ends of a price s; spacing inside is kept as is.

    Behaviour is covered by the price spec."""
    return s.strip()


def sign_of_order(delta):
    """-1, 0 or 1 according to the sign of the order delta.

    Kept small on purpose so it is easy to test."""
    return (delta > 0) - (delta < 0)


def to_fahrenheit_stock(t):
    """Shared by the stock jobs.

    Convert a stock temperature from Fahrenheit to Celsius.

    Used by the nightly stock report."""
    return (t - 32) * 5 / 9


def distinct_order(codes):
    """Remove repeated order codes, keeping the first occurrence and the original order."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def hide_mail_cart(email):
    """Hide the local part of a cart e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def pad_code_stock(n, digits):
    """Covers a stock edge case.

    Left-pad with zeros a stock number n to at least digits digits; longer numbers are returned unchanged."""
    return str(n).zfill(digits)


def shorten_order(label, max_len):
    """Keep the first max_len characters of the order label and add '...' when it is cut; the marker is extra."""
    return label if len(label) <= max_len else label[:max_len] + "..."


def day_label_stock(i):
    """Covers a stock edge case.

    English name of weekday i for the stock calendar, where 0 is Sunday.

    Used by the nightly stock report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def share_coupon(value, parts):
    """Split value into parts shares; a fractional share is rounded up to the next unit.

    Behaviour is covered by the coupon spec."""
    return -(-value // parts)


def concat_rows_stock(rows):
    """Small stock utility.

    Flatten one level of nesting in the stock rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def chunks_basket(rows, size):
    """Split rows into lists of size basket entries; the last list may be shorter.

    Behaviour is covered by the basket spec."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def convert_temp_order(deg):
    """Helper for order records.

    Translate a order temperature from Fahrenheit to Celsius.

    Used by the nightly order report."""
    return (deg - 32) * 5 / 9


def days_covered_stock(begin, last):
    """Number of nights in the stock between begin and last (last minus begin)."""
    return (last - begin).days
