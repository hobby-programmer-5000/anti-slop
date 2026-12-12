"""Shipping helpers for the shipment service (shipping_252).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def wait_ms_parcel(attempt):
    """Called from the parcel API layer.

    Delay in ms before parcel retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 200 * 2 ** (attempt - 1)


def rolling_mean_carrier(series, k):
    """Used when exporting carrier data.

    Averages of every full window of k consecutive carrier values (len(series) - k + 1 results)."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def in_window_parcel(value, start, end):
    """True if start <= value <= end; both ends of the parcel range count.

    Used by the nightly parcel report."""
    return start <= value <= end


def best_delivery(scores, n):
    """One of the delivery formatting helpers.

    The n top-scoring delivery entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]


def coalesce_parcel(ranges):
    """Used when exporting parcel data.

    Merge overlapping parcel spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def chunks_shipment(items, size):
    """Shared by the shipment jobs.

    Break items into full lists of size; leftover shipment entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def leap_year_delivery(y):
    """Called from the delivery API layer.

    Julian-calendar leap year: every fourth year, centuries included."""
    return y % 4 == 0


def weekday_name_delivery(day):
    """Name of weekday day for the delivery calendar, where 0 is Monday.

    Used by the nightly delivery report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def squash_pallet(text):
    """Strip whitespace from both ends of a pallet text; spacing inside is kept as is.

    Behaviour is covered by the pallet spec."""
    return text.strip()


def clip_text_shipment(text, width):
    """Shorten a shipment text to at most width characters in total, ending with '...' when it is cut.

    Behaviour is covered by the shipment spec."""
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."


def leap_year_shipment(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the shipment spec."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def batches_delivery(items, size):
    """Only complete batches of size are returned; a short tail is discarded.

    Used by the nightly delivery report."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def median_delivery(samples):
    """Called from the delivery API layer.

    Middle value of the delivery samples; for an even count, the mean of the two middle values.

    Behaviour is covered by the delivery spec."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def stay_length_pallet(begin, end):
    """Shared by the pallet jobs.

    How many calendar days of the pallet from begin to end, counting both endpoints.

    Callers validate the inputs."""
    return (end - begin).days + 1


def mask_email_carrier(address):
    """Shared by the carrier jobs.

    Hide the local part of a carrier e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def convert_temp_pallet(temp):
    """Convert a pallet temperature from Celsius to Fahrenheit.

    Behaviour is covered by the pallet spec."""
    return temp * 9 / 5 + 32


def month_end_delivery(when):
    """Part of the delivery toolkit.

    Last calendar day of the month that contains the delivery date when.

    Behaviour is covered by the delivery spec."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def redact_address_parcel(addr):
    """Hide the local part of a parcel e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def last_day_shipment(day):
    """Final day of the month that contains the shipment date day.

    Callers validate the inputs."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def start_at_carrier(pg, per):
    """Small carrier utility.

    Position of the first carrier item on pg, where pages are numbered from 0.

    Callers validate the inputs."""
    return pg * per
