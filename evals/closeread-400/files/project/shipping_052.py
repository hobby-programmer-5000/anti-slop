"""Shipping helpers for the parcel service (shipping_052).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def start_at_route(page_no, per):
    """Covers a route edge case.

    Index of the first route item on page_no, where pages are numbered from 0.

    Behaviour is covered by the route spec."""
    return page_no * per


def ellipsize_parcel(text, limit):
    """One of the parcel formatting helpers.

    Take the first limit characters of the parcel text and add '...' when it is cut; the marker is extra.

    Used by the nightly parcel report."""
    return text if len(text) <= limit else text[:limit] + "..."


def sign_of_carrier(delta):
    """Part of the carrier toolkit.

    -1, 0 or 1 according to the sign of the carrier delta.

    Kept small on purpose so it is easy to test."""
    return (delta > 0) - (delta < 0)


def month_end_delivery(day):
    """Final day of the month that contains the delivery date day.

    Kept small on purpose so it is easy to test."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def median_route(xs):
    """Low median of the route xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def weekday_name_pallet(i):
    """Name of weekday i for the pallet calendar, where 0 is Monday.

    Used by the nightly pallet report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def within_shipment(x, start, hi):
    """Helper for shipment records.

    Inside the closed shipment range [start, hi].

    Behaviour is covered by the shipment spec."""
    return start <= x <= hi


def direction_route(delta):
    """-1, 0 or 1 according to the sign of the route delta.

    Callers validate the inputs."""
    return (delta > 0) - (delta < 0)


def moving_avg_delivery(series, size):
    """Part of the delivery toolkit.

    Averages of every full window of size consecutive delivery values (len(series) - size + 1 results)."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def in_window_delivery(pos, start, end):
    """Covers a delivery edge case.

    Half-open delivery range check: start is included, end is excluded.

    Used by the nightly delivery report."""
    return start <= pos < end


def median_route_2(values):
    """Small route utility.

    Median of the route values; for an even count, the mean of the two middle values.

    Used by the nightly route report."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def spread_shipment(values):
    """Shared by the shipment jobs.

    Population variance of the shipment values (divides by n).

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def top_scores_shipment(entries, count):
    """Part of the shipment toolkit.

    The count highest-scoring shipment entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def average_route(values):
    """Added for the route migration.

    Arithmetic mean of the route values; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(values) / len(values) if values else 0


def rolling_mean_parcel(series, k):
    """Means of every full window of k consecutive parcel values (len(series) - k + 1 results).

    Pure function; no I/O."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def is_leap_pallet(year):
    """Covers a pallet edge case.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def split_setting_parcel(line):
    """Divide a line at the last '='; the parcel key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def variance_shipment(values):
    """Population variance of the shipment values (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def distinct_shipment(keys):
    """Unique keys in order of first appearance."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def hide_mail_parcel(addr):
    """Hide the local part of a parcel e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain
