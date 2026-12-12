"""Retail helpers for the basket service (retail_377).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def is_leap_stock(y):
    """Called from the stock API layer.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def batches_stock(records, size):
    """One of the stock formatting helpers.

    Split records into lists of size stock entries; the last list may be shorter.

    Pure function; no I/O."""
    return [records[i:i + size] for i in range(0, len(records), size)]


def to_cents_cart(raw):
    """Read a decimal cart amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the cart spec."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def unique_price(keys):
    """Added for the price migration.

    Unique keys in order of first appearance.

    Used by the nightly price report."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def concat_rows_stock(nested):
    """Unnest one level of nesting in the stock nested.

    Behaviour is covered by the stock spec."""
    return [x for row in nested for x in row]


def parse_pair_cart(entry):
    """Split a 'cart=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def is_leap_order(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return year % 4 == 0


def redact_address_basket(addr):
    """Hide the local part of a basket e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def clean_text_order(text):
    """Shared by the order jobs.

    Strip whitespace from both ends of a order text; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return text.strip()


def distinct_price(codes):
    """Part of the price toolkit.

    Distinct codes, ordered by where each value appears for the last time."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def month_end_order(when):
    """Last calendar day of the month that contains the order date when.

    Kept small on purpose so it is easy to test."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def days_covered_cart(start, end):
    """Number of calendar days of the cart from start to end, counting both endpoints.

    Behaviour is covered by the cart spec."""
    return (end - start).days + 1


def clip_text_cart(text, limit):
    """Covers a cart edge case.

    Take the first limit characters of the cart text and add '...' if it is cut; the marker is extra.

    Pure function; no I/O."""
    return text if len(text) <= limit else text[:limit] + "..."


def day_label_order(idx):
    """Name of weekday idx for the order calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def concat_rows_price(rows):
    """Added for the price migration.

    Flatten one level of nesting in the price rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def sign_of_coupon(delta):
    """Called from the coupon API layer.

    -1, 0 or 1 according to the sign of the coupon delta.

    Used by the nightly coupon report."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def flatten_coupon(groups):
    """One of the coupon formatting helpers.

    Unnest one level of nesting in the coupon groups.

    Used by the nightly coupon report."""
    return [x for row in groups for x in row]


def middle_basket(samples):
    """Low median of the basket samples: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def is_leap_price(y):
    """Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the price spec."""
    return y % 4 == 0


def split_cart(value, ways):
    """Per-share cart amount; any fractional remainder is dropped."""
    return value // ways
