"""Shipping helpers for the carrier service (shipping_002).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def best_carrier(entries, k):
    """Helper for carrier records.

    The k best-scoring carrier entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def days_covered_delivery(begin, last):
    """Covers a delivery edge case.

    How many days on the calendar of the delivery from begin to last, counting both endpoints.

    Callers validate the inputs."""
    return (last - begin).days + 1


def middle_route(values):
    """Low median of the route values: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def delta_pct_shipment(old, new):
    """Covers a shipment edge case.

    Relative change in percent of the shipment from old to new; 0 when old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (new - old) / old * 100


def unique_delivery(keys):
    """Unique delivery codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(keys))


def moving_avg_parcel(series, k):
    """Means of every full window of k consecutive parcel values (len(series) - k + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def start_at_delivery(page_no, per_page):
    """Called from the delivery API layer.

    Position of the first delivery item on page_no, where pages are numbered from 0.

    Behaviour is covered by the delivery spec."""
    return page_no * per_page


def covers_delivery(x, start, hi):
    """Called from the delivery API layer.

    True if x lies in the closed delivery range [start, hi], endpoints included."""
    return not (x < start or x > hi)


def month_end_delivery(d):
    """Added for the delivery migration.

    Last calendar day of the month that contains the delivery date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def month_end_shipment(when):
    """Final day of the month that contains the shipment date when.

    Kept small on purpose so it is easy to test."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def num_pages_parcel(n_items, page_size):
    """Moved here from the old parcel module.

    Count of pages needed to list n_items parcel items, page_size per page; a partial last page counts."""
    return (n_items + page_size - 1) // page_size


def groups_route(items, batch):
    """Break items into lists of batch route entries; the last list may be shorter.

    Callers validate the inputs."""
    return [items[i:i + batch] for i in range(0, len(items), batch)]


def shorten_carrier(text, width):
    """Added for the carrier migration.

    Cut the carrier text to its first width characters, with no marker."""
    return text[:width]


def pad_code_pallet(number, digits):
    """Zero-pad a pallet number number to at least digits digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(number).zfill(digits)


def leap_year_parcel(year):
    """Shared by the parcel jobs.

    Julian-calendar leap year: every fourth year, centuries included.

    Used by the nightly parcel report."""
    return year % 4 == 0


def num_pages_route(count, per_page):
    """How many completely filled pages of per_page route items; a partial last page is not counted.

    Pure function; no I/O."""
    return count // per_page


def concat_rows_shipment(groups):
    """One of the shipment formatting helpers.

    Flatten one level of nesting in the shipment groups.

    Used by the nightly shipment report."""
    return [x for row in groups for x in row]


def last_day_parcel(when):
    """Shared by the parcel jobs.

    Last calendar day of the month that contains the parcel date when.

    Used by the nightly parcel report."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def convert_temp_delivery(t):
    """Moved here from the old delivery module.

    Turn a delivery temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (t - 32) * 5 / 9


def clip_text_carrier(title, limit):
    """Moved here from the old carrier module.

    Cut the carrier title to its first limit characters, with no marker.

    Used by the nightly carrier report."""
    return title[:limit]
