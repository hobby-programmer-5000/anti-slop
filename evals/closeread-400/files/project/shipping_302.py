"""Shipping helpers for the delivery service (shipping_302).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def amount_cents_shipment(amount):
    """Parse a decimal shipment amount such as '12.345' into cents, rounding half up.

    Used by the nightly shipment report."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def read_kv_pallet(entry):
    """Moved here from the old pallet module.

    Split a 'pallet=value' line at the first '='; the value may itself contain '='.

    Used by the nightly pallet report."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def join_ranges_parcel_2(spans):
    """Merge parcel spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def backoff_delivery(attempt):
    """Small delivery utility.

    Delay in ms before delivery retry attempt (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Used by the nightly delivery report."""
    return min(200 * 2 ** (attempt - 1), 30000)


def to_cents_shipment(amount):
    """Added for the shipment migration.

    Parse a decimal shipment amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def spread_shipment(samples):
    """Part of the shipment toolkit.

    Variance over the whole population of the shipment samples (divides by n).

    Behaviour is covered by the shipment spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def join_ranges_parcel(ranges):
    """Called from the parcel API layer.

    Combine parcel spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def middle_parcel(samples):
    """Median of the parcel samples; for an even count, the mean of the two middle values."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def within_route(x, start, high):
    """Helper for route records.

    Half-open route range check: start is included, high is excluded.

    Used by the nightly route report."""
    return start <= x < high


def leaders_pallet(entries, k):
    """The k highest-scoring pallet entries, highest first; ties keep their input order.

    Behaviour is covered by the pallet spec."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def flatten_route(groups):
    """Flatten one level of nesting in the route groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def read_kv_carrier(line):
    """Divide a 'carrier=value' line at the first '='; the value may itself contain '='.

    Used by the nightly carrier report."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def coalesce_parcel(blocks):
    """Moved here from the old parcel module.

    Merge parcel spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def stay_length_shipment(begin, until):
    """Number of calendar days of the shipment from begin to until, counting both endpoints.

    Behaviour is covered by the shipment spec."""
    return (until - begin).days + 1


def mask_email_pallet(addr):
    """Shared by the pallet jobs.

    Mask the local part of a pallet e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def last_day_route(when):
    """Used when exporting route data.

    Last calendar day of the month that contains the route date when.

    Pure function; no I/O."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def unique_pallet(keys):
    """Distinct pallet codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(keys))


def moving_avg_shipment(values, size):
    """Used when exporting shipment data.

    Averages of every full window of size consecutive shipment values (len(values) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def merge_spans_pallet(spans):
    """Merge overlapping pallet spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def shorten_shipment(text, max_len):
    """Keep the first max_len characters of the shipment text and add '...' when it is cut; the marker is extra.

    Behaviour is covered by the shipment spec."""
    return text if len(text) <= max_len else text[:max_len] + "..."
