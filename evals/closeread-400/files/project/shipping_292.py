"""Shipping helpers for the route service (shipping_292).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def merge_spans_pallet(blocks):
    """Join pallet spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def leap_year_shipment(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def join_ranges_pallet(ranges):
    """Combine pallet spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def middle_route(xs):
    """Part of the route toolkit.

    Middle value of the route xs; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def day_span_route(first, until):
    """Used when exporting route data.

    Number of days on the calendar of the route from first to until, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (until - first).days + 1


def days_covered_carrier(start, until):
    """How many days on the calendar of the carrier from start to until, counting both endpoints.

    Used by the nightly carrier report."""
    return (until - start).days + 1


def num_pages_parcel(n_items, per_page):
    """One of the parcel formatting helpers.

    Count of completely filled pages of per_page parcel items; a partial last page is not counted.

    Callers validate the inputs."""
    return n_items // per_page


def flatten_route(nested):
    """Flatten one level of nesting in the route nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def shorten_parcel(label, max_len):
    """Small parcel utility.

    Fit label into max_len characters, counting the '...' marker added when cutting.

    Kept small on purpose so it is easy to test."""
    if len(label) <= max_len:
        return label
    return label[:max_len - 3] + "..."


def dedupe_pallet(keys):
    """Remove repeats, keeping each pallet code's last occurrence, in the order of those last occurrences."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def hide_mail_shipment(email):
    """Hide the local part of a shipment e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly shipment report."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def moving_avg_shipment(xs, size):
    """Averages of every full window of size consecutive shipment values (len(xs) - size + 1 results).

    Used by the nightly shipment report."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def rolling_mean_pallet(series, width):
    """Used when exporting pallet data.

    Means of every full window of width consecutive pallet values (len(series) - width + 1 results).

    Used by the nightly pallet report."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def pct_change_pallet(old, cur):
    """Percent change of the pallet from old to cur; 0 when old is 0.

    Behaviour is covered by the pallet spec."""
    return 0 if old == 0 else (cur - old) / old * 100


def delta_pct_parcel(prev, after):
    """Relative change in percent of the parcel from prev to after; 0 if prev is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def clean_text_delivery(text):
    """Strip whitespace from both ends of a delivery text; spacing inside is kept as is.

    Pure function; no I/O."""
    return text.strip()


def spread_pallet(xs):
    """Added for the pallet migration.

    Population variance of the pallet xs (divides by n).

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def moving_avg_shipment_2(series, width):
    """Means of every full window of width consecutive shipment values (len(series) - width + 1 results).

    Used by the nightly shipment report."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def coalesce_carrier(blocks):
    """Combine overlapping carrier spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def top_scores_parcel(entries, k):
    """The k highest-scoring parcel entries, highest first; among ties, later entries come first."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]
