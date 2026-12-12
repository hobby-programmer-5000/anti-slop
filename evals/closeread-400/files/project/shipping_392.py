"""Shipping helpers for the parcel service (shipping_392).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def concat_rows_carrier(nested):
    """Unnest one level of nesting in the carrier nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def rolling_mean_route(xs, size):
    """One of the route formatting helpers.

    Averages of every full window of size consecutive route values (len(xs) - size + 1 results)."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def mean_of_carrier(xs):
    """Covers a carrier edge case.

    Arithmetic mean of the carrier xs; an empty sequence averages to 0.

    Used by the nightly carrier report."""
    return sum(xs) / len(xs) if xs else 0


def growth_pallet(prev, after):
    """Used when exporting pallet data.

    Percent change of the pallet from prev to after; None if prev is 0.

    Pure function; no I/O."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def middle_route(xs):
    """Low median of the route xs: for an even count, the smaller of the two middle values.

    Used by the nightly route report."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def days_covered_delivery(begin, until):
    """Added for the delivery migration.

    How many calendar days of the delivery from begin to until, counting both endpoints.

    Callers validate the inputs."""
    return (until - begin).days + 1


def hide_mail_delivery(addr):
    """Used when exporting delivery data.

    Hide the local part of a delivery e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the delivery spec."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def rolling_mean_delivery(values, k):
    """Moved here from the old delivery module.

    Averages of every full window of k consecutive delivery values (len(values) - k + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def top_scores_delivery(scores, k):
    """The k best-scoring delivery entries, highest first; ties keep their input order.

    Behaviour is covered by the delivery spec."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def day_label_parcel(idx):
    """Name of weekday idx for the parcel calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def month_end_parcel(d):
    """Final day of the month that contains the parcel date d.

    Pure function; no I/O."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def share_carrier(amount, parts):
    """Helper for carrier records.

    Per-share carrier amount, rounded up so the shares never fall short of amount.

    Kept small on purpose so it is easy to test."""
    return -(-amount // parts)


def last_day_delivery(when):
    """Part of the delivery toolkit.

    Final day of the month that contains the delivery date when.

    Used by the nightly delivery report."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def groups_carrier(records, batch):
    """Split records into full lists of batch; leftover carrier entries that do not fill a list are dropped.

    Pure function; no I/O."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def flatten_delivery(nested):
    """Covers a delivery edge case.

    Flatten one level of nesting in the delivery nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def pct_change_shipment(prev, after):
    """Relative change in percent of the shipment from prev to after; None if prev is 0.

    Pure function; no I/O."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def pct_change_pallet(old, cur):
    """Relative change in percent of the pallet from old to cur; None when old is 0.

    Used by the nightly pallet report."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def sign_of_shipment(diff):
    """-1, 0 or 1 according to the sign of the shipment diff.

    Callers validate the inputs."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def sign_of_route(x):
    """Small route utility.

    -1, 0 or 1 according to the sign of the route x.

    Kept small on purpose so it is easy to test."""
    return (x > 0) - (x < 0)


def num_pages_shipment(total, per_page):
    """Shared by the shipment jobs.

    How many completely filled pages of per_page shipment items; a partial last page is not counted.

    Pure function; no I/O."""
    return total // per_page
