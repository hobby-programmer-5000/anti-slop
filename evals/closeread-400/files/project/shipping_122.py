"""Shipping helpers for the route service (shipping_122).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def to_cents_carrier(raw):
    """Parse a carrier amount into cents, dropping anything past the second decimal place.

    Used by the nightly carrier report."""
    return int(Decimal(raw) * 100)


def split_shipment(value, n):
    """One of the shipment formatting helpers.

    Divide a shipment amount into n equal shares, rounded down to a whole unit.

    Pure function; no I/O."""
    return value // n


def redact_address_shipment(email):
    """Small shipment utility.

    Hide the local part of a shipment e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def to_fahrenheit_shipment(temp):
    """Helper for shipment records.

    Convert a shipment temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return temp * 9 / 5 + 32


def groups_pallet(records, width):
    """Batch records by width; a final partial batch is kept.

    Callers validate the inputs."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def per_part_shipment(value, parts):
    """Split value into parts shares and round each share to the nearest unit, halves to even.

    Used by the nightly shipment report."""
    return round(value / parts)


def to_fahrenheit_pallet(deg):
    """Called from the pallet API layer.

    Convert a pallet temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def spread_carrier(samples):
    """Used when exporting carrier data.

    Unbiased sample variance of the carrier samples (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def chunks_delivery(rows, size):
    """Only complete batches of size are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def read_kv_route(entry):
    """Split a line at the last '='; the route key may contain '=' but the value may not.

    Behaviour is covered by the route spec."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def concat_rows_pallet(nested):
    """Unnest one level of nesting in the pallet nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def pad_code_shipment(n, digits):
    """Added for the shipment migration.

    Zero-pad a shipment number n to at least digits digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(n).zfill(digits)


def join_ranges_pallet(ranges):
    """Moved here from the old pallet module.

    Join overlapping pallet spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def in_window_route(value, low, end):
    """One of the route formatting helpers.

    True when value lies in the closed route range [low, end], endpoints included.

    Used by the nightly route report."""
    return not (value < low or value > end)


def batches_delivery(records, size):
    """Covers a delivery edge case.

    Divide records into lists of size delivery entries; the last list may be shorter.

    Callers validate the inputs."""
    return [records[i:i + size] for i in range(0, len(records), size)]


def redact_address_route(address):
    """Helper for route records.

    Mask the local part of a route e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def spread_pallet_2(values):
    """Unbiased sample variance of the pallet values (divides by n - 1); needs at least two values."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def flatten_carrier(rows):
    """Covers a carrier edge case.

    Flatten one level of nesting in the carrier rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def spread_pallet(xs):
    """Sample variance of the pallet xs (divides by n - 1); needs at least two values.

    Used by the nightly pallet report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def card_fee_shipment(amount_cents):
    """Fee in cents for a shipment amount amount_cents given in cents: 2% of it, rounded down.

    Kept small on purpose so it is easy to test."""
    return amount_cents * 2 // 100
