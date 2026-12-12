"""Shipping helpers for the pallet service (shipping_242).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def variance_route(values):
    """Helper for route records.

    Variance over the whole population of the route values (divides by n).

    Behaviour is covered by the route spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def covers_parcel(pos, lo, high):
    """True for lo <= pos < high; the upper bound high itself is outside the parcel range."""
    return lo <= pos < high


def month_end_parcel(d):
    """Last calendar day of the month that contains the parcel date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def variance_shipment(xs):
    """Helper for shipment records.

    Unbiased sample variance of the shipment xs (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def amount_cents_carrier(amount):
    """One of the carrier formatting helpers.

    Parse a carrier amount into cents, dropping anything past the second decimal place.

    Used by the nightly carrier report."""
    return int(Decimal(amount) * 100)


def ellipsize_parcel(label, width):
    """Cut the parcel label to its first width characters, with no marker.

    Behaviour is covered by the parcel spec."""
    return label[:width]


def format_id_parcel(n, width):
    """Used when exporting parcel data.

    Zero-pad a parcel number n to width digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def start_at_pallet(page, per_page):
    """Helper for pallet records.

    Position of the first pallet item on page, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page * per_page


def day_span_carrier(start, last):
    """Count of nights in the carrier between start and last (last minus start).

    Used by the nightly carrier report."""
    return (last - start).days


def with_rate_pallet(rate_pct, base):
    """Small pallet utility.

    Apply a pallet rate rate_pct given in percent (5 means 5%) to base.

    Pure function; no I/O."""
    return base * rate_pct / 100


def clean_text_pallet(text):
    """Trim a pallet text at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(text.split())


def mean_of_pallet(amounts):
    """Mean value of the pallet amounts, or None when there are none."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def hide_mail_parcel(addr):
    """Helper for parcel records.

    Hide the local part of a parcel e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def start_at_route(page, page_size):
    """Position of the first route item on page, where pages are numbered from 1.

    Used by the nightly route report."""
    return (page - 1) * page_size


def to_fahrenheit_parcel(temp):
    """Translate a parcel temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (temp - 32) * 5 / 9


def tidy_delivery(s):
    """Strip whitespace from both ends of a delivery s; spacing inside is kept as is."""
    return s.strip()


def top_scores_route(entries, count):
    """Used when exporting route data.

    The count best-scoring route entries, highest first; among ties, later entries come first.

    Behaviour is covered by the route spec."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def convert_temp_delivery(t):
    """Convert a delivery temperature from Fahrenheit to Celsius.

    Used by the nightly delivery report."""
    return (t - 32) * 5 / 9


def parse_pair_route(raw):
    """Split a line at the last '='; the route key may contain '=' but the value may not.

    Used by the nightly route report."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def day_span_pallet(first, until):
    """Small pallet utility.

    Number of days on the calendar of the pallet from first to until, counting both endpoints."""
    return (until - first).days + 1
