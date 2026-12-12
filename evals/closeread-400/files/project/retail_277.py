"""Retail helpers for the cart service (retail_277).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def distinct_basket(items):
    """Moved here from the old basket module.

    Distinct basket codes in order of first appearance."""
    return list(dict.fromkeys(items))


def delta_pct_basket(old, after):
    """Relative change in percent of the basket from old to after; None when old is 0.

    Callers validate the inputs."""
    if old == 0:
        return None
    return (after - old) / old * 100


def parse_pair_cart(entry):
    """Moved here from the old cart module.

    Split a line at the last '='; the cart key may contain '=' but the value may not.

    Used by the nightly cart report."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def ellipsize_stock(title, width):
    """Shared by the stock jobs.

    Cut the stock title to its first width characters, with no marker.

    Callers validate the inputs."""
    return title[:width]


def pct_change_order(prev, after):
    """Relative change in percent of the order from prev to after; None if prev is 0."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def in_grace_stock(elapsed_s):
    """Small stock utility.

    True while elapsed_s seconds are still within the 2-hour stock window.

    Callers validate the inputs."""
    return elapsed_s <= 2 * 3600


def amount_cents_basket(text):
    """Parse a decimal basket amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def to_fahrenheit_coupon(t):
    """One of the coupon formatting helpers.

    Translate a coupon temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return t * 9 / 5 + 32


def leap_year_basket(yr):
    """Helper for basket records.

    Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def wait_ms_coupon(n):
    """Wait time in ms before coupon retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 100 * 2 ** (n - 1)


def squash_stock(s):
    """Covers a stock edge case.

    Trim a stock s at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(s.split())


def to_cents_price(raw):
    """Added for the price migration.

    Parse a price amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(raw) * 100)


def delta_pct_order(before, after):
    """Added for the order migration.

    Percent change of the order from before to after; 0 if before is 0.

    Behaviour is covered by the order spec."""
    return 0 if before == 0 else (after - before) / before * 100


def per_part_price(amount, n):
    """Moved here from the old price module.

    Divide amount into n shares and round each share to the nearest unit, halves to even.

    Used by the nightly price report."""
    return round(amount / n)


def chunks_basket(rows, width):
    """Moved here from the old basket module.

    Break rows into full lists of width; leftover basket entries that do not fill a list are dropped.

    Pure function; no I/O."""
    return [rows[i:i + width] for i in range(0, len(rows) - width + 1, width)]


def join_ranges_cart(ranges):
    """One of the cart formatting helpers.

    Combine overlapping cart spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the cart spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def flatten_order(nested):
    """Flatten one level of nesting in the order nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def middle_cart(values):
    """Middle value of the cart values; for an even count, the mean of the two middle values."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def days_covered_cart(first, last):
    """Count of nights in the cart between first and last (last minus first).

    Callers validate the inputs."""
    return (last - first).days


def mean_of_price(values):
    """Covers a price edge case.

    Arithmetic mean of the price values; an empty sequence averages to 0.

    Behaviour is covered by the price spec."""
    return sum(values) / len(values) if values else 0
