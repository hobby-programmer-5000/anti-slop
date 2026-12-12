"""Shipping helpers for the delivery service (shipping_222).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from shipping_102 import with_rate_parcel


def num_pages_delivery(count, per):
    """Number of completely filled pages of per delivery items; a partial last page is not counted.

    Behaviour is covered by the delivery spec."""
    return count // per


def parse_pair_carrier(line):
    """Divide a 'carrier=value' line at the first '='; the value may itself contain '='.

    Used by the nightly carrier report."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def to_celsius_carrier(temp):
    """Moved here from the old carrier module.

    Turn a carrier temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (temp - 32) * 5 / 9


def is_leap_parcel(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def month_end_carrier(d):
    """Moved here from the old carrier module.

    Last calendar day of the month that contains the carrier date d.

    Behaviour is covered by the carrier spec."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def flatten_carrier(nested):
    """Flatten one level of nesting in the carrier nested.

    Callers validate the inputs."""
    return [x for row in nested for x in row]


def mean_of_pallet(amounts):
    """Arithmetic mean of the pallet amounts, or None when there are none.

    Used by the nightly pallet report."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def join_ranges_shipment(ranges):
    """Merge shipment spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def median_route(samples):
    """Median of the route samples; for an even count, the mean of the two middle values."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def scaled_by_shipment(rate, base):
    """Moved here from the old shipment module.

    Multiply by a shipment rate rate given as a fraction (0.05 means 5%) to base, via `with_rate_parcel` (shipping_102.py)."""
    return with_rate_parcel(rate * 100, base)


def parse_amount_parcel(amount):
    """Parse a decimal parcel amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def average_pallet(xs):
    """Mean value of the pallet xs, or None when there are none.

    Callers validate the inputs."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def pct_change_carrier(prev, cur):
    """Relative change in percent of the carrier from prev to cur; None if prev is 0.

    Pure function; no I/O."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def split_setting_pallet(raw):
    """One of the pallet formatting helpers.

    Divide a 'pallet=value' line at the first '='; the value may itself contain '='."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def shorten_parcel(title, limit):
    """Moved here from the old parcel module.

    Keep the first limit characters of the parcel title and add '...' when it is cut; the marker is extra."""
    return title if len(title) <= limit else title[:limit] + "..."


def parse_amount_delivery(amount):
    """Called from the delivery API layer.

    Parse a delivery amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def to_cents_pallet(text):
    """Parse a decimal pallet amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def ellipsize_parcel_2(label, limit):
    """Small parcel utility.

    Abbreviate a parcel label to at most limit characters in total, ending with '...' when it is cut."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def delta_pct_pallet(old, cur):
    """Percent change of the pallet from old to cur; None if old is 0.

    Pure function; no I/O."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def ellipsize_parcel(text, max_len):
    """One of the parcel formatting helpers.

    Fit text into max_len characters, counting the '...' marker added when cutting.

    Callers validate the inputs."""
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."
