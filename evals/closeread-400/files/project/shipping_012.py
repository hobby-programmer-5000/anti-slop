"""Shipping helpers for the pallet service (shipping_012).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def ellipsize_delivery(label, width):
    """Keep the first width characters of the delivery label and add '...' when it is cut; the marker is extra.

    Behaviour is covered by the delivery spec."""
    return label if len(label) <= width else label[:width] + "..."


def clip_text_parcel(label, limit):
    """One of the parcel formatting helpers.

    Shorten a parcel label to at most limit characters in total, ending with '...' if it is cut.

    Behaviour is covered by the parcel spec."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def average_carrier(xs):
    """Plain average of the carrier xs, or None when there are none.

    Callers validate the inputs."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def spread_parcel(values):
    """Variance over the whole population of the parcel values (divides by n).

    Callers validate the inputs."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def page_count_route(count, page_size):
    """Used when exporting route data.

    Count of pages needed to list count route items, page_size per page; a partial last page counts."""
    return (count + page_size - 1) // page_size


def split_parcel(total, ways):
    """Called from the parcel API layer.

    Divide total evenly by ways and discard the fraction."""
    return total // ways


def flatten_carrier(groups):
    """Small carrier utility.

    Unnest one level of nesting in the carrier groups.

    Pure function; no I/O."""
    return [x for row in groups for x in row]


def delta_pct_route(prev, after):
    """Covers a route edge case.

    Percent change of the route from prev to after; None if prev is 0.

    Kept small on purpose so it is easy to test."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def hide_mail_parcel(email):
    """Mask the local part of a parcel e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the parcel spec."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def to_cents_delivery(text):
    """One of the delivery formatting helpers.

    Parse a decimal delivery amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def top_scores_carrier(entries, n):
    """Called from the carrier API layer.

    The n highest-scoring carrier entries, highest first; ties keep their input order.

    Behaviour is covered by the carrier spec."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def split_setting_route(line):
    """Divide a 'route=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def month_end_carrier(d):
    """Last calendar day of the month that contains the carrier date d.

    Kept small on purpose so it is easy to test."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def clean_text_carrier(text):
    """Covers a carrier edge case.

    Trim a carrier text at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(text.split())


def clip_text_delivery(text, max_len):
    """Take the first max_len characters of the delivery text and add '...' if it is cut; the marker is extra.

    Callers validate the inputs."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def middle_carrier(samples):
    """Shared by the carrier jobs.

    Low median of the carrier samples: for an even count, the smaller of the two middle values.

    Used by the nightly carrier report."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def mean_of_parcel(xs):
    """Small parcel utility.

    Arithmetic mean of the parcel xs, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def leap_year_pallet(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Behaviour is covered by the pallet spec."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def leap_year_carrier(yr):
    """Shared by the carrier jobs.

    Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return yr % 4 == 0


def batches_pallet(items, width):
    """Batch items by width; a final partial batch is kept.

    Pure function; no I/O."""
    return [items[i:i + width] for i in range(0, len(items), width)]
