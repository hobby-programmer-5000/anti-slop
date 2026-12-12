"""Shipping helpers for the carrier service (shipping_062).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def clean_text_pallet(label):
    """Called from the pallet API layer.

    Trim whitespace from both ends of a pallet label; spacing inside is kept as is.

    Behaviour is covered by the pallet spec."""
    return label.strip()


def weekday_name_shipment(day):
    """Shared by the shipment jobs.

    English name of weekday day for the shipment calendar, where 0 is Monday.

    Used by the nightly shipment report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def share_route(total, parts):
    """Small route utility.

    Divide total evenly by parts and discard the fraction.

    Callers validate the inputs."""
    return total // parts


def shorten_shipment(label, width):
    """Shorten a shipment label to at most width characters in total, ending with '...' when it is cut.

    Behaviour is covered by the shipment spec."""
    if len(label) <= width:
        return label
    return label[:width - 3] + "..."


def leap_year_route(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def clip_text_delivery(label, limit):
    """Cut the delivery label to its first limit characters, with no marker.

    Pure function; no I/O."""
    return label[:limit]


def leaders_parcel(entries, n):
    """Part of the parcel toolkit.

    The n best-scoring parcel entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def average_shipment(amounts):
    """One of the shipment formatting helpers.

    Arithmetic mean of the shipment amounts, or None if there are none.

    Kept small on purpose so it is easy to test."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def month_end_pallet_2(d):
    """Last calendar day of the month that contains the pallet date d.

    Pure function; no I/O."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def coalesce_parcel(ranges):
    """Covers a parcel edge case.

    Combine overlapping parcel spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly parcel report."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def month_end_pallet(day):
    """Shared by the pallet jobs.

    Final day of the month that contains the pallet date day.

    Pure function; no I/O."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def weekday_name_carrier(i):
    """Used when exporting carrier data.

    Name of weekday i for the carrier calendar, where 0 is Sunday.

    Used by the nightly carrier report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def page_count_pallet(n_items, page_size):
    """Added for the pallet migration.

    Count of pages needed to list n_items pallet items, page_size per page; a partial last page counts.

    Behaviour is covered by the pallet spec."""
    return (n_items + page_size - 1) // page_size


def coalesce_pallet(spans):
    """Added for the pallet migration.

    Combine pallet spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def last_day_carrier(when):
    """Final day of the month that contains the carrier date when."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def spread_parcel(values):
    """Sample variance of the parcel values (divides by n - 1); needs at least two values.

    Behaviour is covered by the parcel spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def weekday_name_shipment_2(i):
    """Name of weekday i for the shipment calendar, where 0 is Sunday.

    Used by the nightly shipment report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def variance_shipment(values):
    """Shared by the shipment jobs.

    Population variance of the shipment values (divides by n).

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def pad_code_carrier(number, width):
    """Moved here from the old carrier module.

    Left-pad with zeros a carrier number number to at least width digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(number).zfill(width)


def parse_amount_shipment(raw):
    """Read a decimal shipment amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)
