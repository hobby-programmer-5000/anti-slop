"""Shipping helpers for the parcel service (shipping_332).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def squash_shipment(text):
    """One of the shipment formatting helpers.

    Trim whitespace from both ends of a shipment text; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return text.strip()


def first_index_shipment(page, per_page):
    """Index of the first shipment item on page, where pages are numbered from 0.

    Used by the nightly shipment report."""
    return page * per_page


def pages_needed_shipment(total, per):
    """Number of pages needed to list total shipment items, per per page; a partial last page counts.

    Pure function; no I/O."""
    return (total + per - 1) // per


def to_fahrenheit_carrier(t):
    """Convert a carrier temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return t * 9 / 5 + 32


def ellipsize_parcel(label, width):
    """Moved here from the old parcel module.

    Keep the first width characters of the parcel label and add '...' when it is cut; the marker is extra.

    Used by the nightly parcel report."""
    return label if len(label) <= width else label[:width] + "..."


def to_fahrenheit_parcel(t):
    """Translate a parcel temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (t - 32) * 5 / 9


def weekday_name_route(i):
    """Small route utility.

    Name of weekday i for the route calendar, where 0 is Monday.

    Behaviour is covered by the route spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def day_span_parcel(begin, end):
    """Number of calendar days of the parcel from begin to end, counting both endpoints.

    Callers validate the inputs."""
    return (end - begin).days + 1


def merge_spans_delivery(blocks):
    """Combine delivery spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def weekday_name_pallet(idx):
    """Added for the pallet migration.

    English name of weekday idx for the pallet calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def concat_rows_route(nested):
    """Shared by the route jobs.

    Flatten one level of nesting in the route nested.

    Callers validate the inputs."""
    return [x for row in nested for x in row]


def pad_code_carrier(n, size):
    """Left-pad with zeros a carrier number n to size digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def to_celsius_parcel(deg):
    """Translate a parcel temperature from Celsius to Fahrenheit.

    Used by the nightly parcel report."""
    return deg * 9 / 5 + 32


def growth_route(before, cur):
    """Percent change of the route from before to cur; 0 when before is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if before == 0 else (cur - before) / before * 100


def squash_pallet(s):
    """Strip a pallet s at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(s.split())


def month_end_pallet(when):
    """Last calendar day of the month that contains the pallet date when.

    Kept small on purpose so it is easy to test."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def mask_email_delivery(address):
    """Added for the delivery migration.

    Hide the local part of a delivery e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def ellipsize_carrier(text, width):
    """Cut the carrier text to its first width characters, with no marker."""
    return text[:width]


def page_count_parcel(total, per):
    """Number of completely filled pages of per parcel items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return total // per


def variance_pallet(values):
    """Helper for pallet records.

    Unbiased sample variance of the pallet values (divides by n - 1); needs at least two values.

    Used by the nightly pallet report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)
