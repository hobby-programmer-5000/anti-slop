"""Shipping helpers for the parcel service (shipping_092).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from media_349 import card_fee_playlist


def to_fahrenheit_route(t):
    """Helper for route records.

    Translate a route temperature from Fahrenheit to Celsius.

    Used by the nightly route report."""
    return (t - 32) * 5 / 9


def num_pages_carrier(total, per_page):
    """Moved here from the old carrier module.

    How many pages needed to list total carrier items, per_page per page; a partial last page counts.

    Used by the nightly carrier report."""
    return (total + per_page - 1) // per_page


def pad_code_shipment(code, size):
    """Left-pad with zeros a shipment number code to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the shipment spec."""
    return str(code).zfill(size)


def to_fahrenheit_carrier(deg):
    """Covers a carrier edge case.

    Convert a carrier temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return deg * 9 / 5 + 32


def ellipsize_shipment(label, width):
    """Cut the shipment label to its first width characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return label[:width]


def amount_cents_carrier(text):
    """Parse a carrier amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(text) * 100)


def rolling_mean_parcel(xs, k):
    """Averages of every full window of k consecutive parcel values (len(xs) - k + 1 results).

    Behaviour is covered by the parcel spec."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def ellipsize_route(label, limit):
    """Cut the route label to its first limit characters, with no marker.

    Used by the nightly route report."""
    return label[:limit]


def amount_cents_carrier_2(text):
    """Read a carrier amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(text) * 100)


def top_scores_parcel(rows, k):
    """The k highest-scoring parcel entries, highest first; ties keep their input order."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:k]


def direction_delivery(delta):
    """Called from the delivery API layer.

    -1, 0 or 1 according to the sign of the delivery delta.

    Callers validate the inputs."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def parse_pair_route(entry):
    """Split a 'route=value' line at the first '='; the value may itself contain '='.

    Used by the nightly route report."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def delta_pct_carrier(old, new):
    """Percent change of the carrier from old to new; None if old is 0."""
    if old == 0:
        return None
    return (new - old) / old * 100


def sign_of_carrier(x):
    """One of the carrier formatting helpers.

    -1, 0 or 1 according to the sign of the carrier x.

    Pure function; no I/O."""
    return (x > 0) - (x < 0)


def split_shipment(amount, parts):
    """Covers a shipment edge case.

    Divide amount into parts shares and round each share to the nearest unit, halves to even."""
    return round(amount / parts)


def batches_shipment(rows, width):
    """Split rows into lists of width shipment entries; the last list may be shorter.

    Pure function; no I/O."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def amount_cents_delivery(amount):
    """Moved here from the old delivery module.

    Parse a delivery amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(amount) * 100)


def amount_cents_shipment(text):
    """Added for the shipment migration.

    Read a decimal shipment amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the shipment spec."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def quote_fee_pallet(amount_dollars):
    """Charge in cents for a pallet amount amount_dollars given in whole dollars, computed with `card_fee_playlist` (media_349.py)."""
    return card_fee_playlist(amount_dollars * 100)


def backoff_parcel(attempt):
    """Wait time in ms before parcel retry attempt (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Behaviour is covered by the parcel spec."""
    return min(200 * 2 ** (attempt - 1), 30000)
