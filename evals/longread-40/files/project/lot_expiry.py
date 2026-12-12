"""First-expiry-first-out handling of dated stock lots.

A lot is a dict with ``lot`` (str code), ``qty`` (int units), ``expiry`` (the last
day the lot may be shipped, a ``datetime.date``) and ``received`` (``datetime.date``).
A lot is usable on its expiry date and expired from the next day. Functions do not
modify their inputs.
"""
import calendar
import datetime


class ShortageError(ValueError):
    """Raised when usable stock cannot cover a requested quantity."""


def is_expired(expiry, on_date):
    """True iff ``on_date`` is strictly after ``expiry``.

    A lot is still usable on its expiry date itself.
    """
    return on_date > expiry


def days_left(expiry, on_date):
    """Calendar days a lot can still be shipped, counting both today and expiry.

    Equals ``(expiry - on_date).days + 1`` for ``on_date <= expiry`` (so a lot
    expiring today has 1 day left) and 0 once expired.
    """
    if on_date > expiry:
        return 0
    return (expiry - on_date).days + 1


def fefo_order(lots):
    """Return the lots sorted first-expiry-first-out.

    Sort keys, in order: ``expiry`` ascending, ``received`` ascending, ``lot``
    code ascending. Returns a new list of the same dict objects; empty input gives
    [].
    """
    return sorted(lots, key=lambda x: (x["expiry"], x["lot"], x["received"]))


def pick_fefo(lots, qty, on_date, min_days_left=1):
    """Allocate ``qty`` units from usable lots in FEFO order.

    A lot is usable if its ``qty`` is positive and ``days_left(expiry, on_date)``
    is at least ``min_days_left`` (so the default 1 admits a lot expiring today).
    Each usable lot is drained fully before the next one is touched. Returns a
    list of ``(lot_code, units_taken)`` with every ``units_taken >= 1``. ``qty``
    of 0 returns []. Raises ValueError if ``qty < 0`` and ShortageError if usable
    stock is smaller than ``qty``.
    """
    if qty < 0:
        raise ValueError("qty must be >= 0")
    taken = []
    need = qty
    for lot in fefo_order(lots):
        if need == 0:
            break
        if lot["qty"] <= 0 or days_left(lot["expiry"], on_date) < min_days_left:
            continue
        take = min(need, lot["qty"])
        taken.append((lot["lot"], take))
        need -= take
    if need > 0:
        raise ShortageError("short by %d units" % need)
    return taken


def expiring_within(lots, on_date, days):
    """Lots that expire between ``on_date`` and ``on_date + days``, both inclusive.

    Lots already expired on ``on_date`` are excluded. The result is in FEFO order.
    Raises ValueError if ``days < 0``.
    """
    if days < 0:
        raise ValueError("days must be >= 0")
    limit = on_date + datetime.timedelta(days=days)
    return [x for x in fefo_order(lots) if on_date <= x["expiry"] <= limit]


def writeoff_qty(lots, on_date):
    """Total units in lots that are expired on ``on_date`` (expiry before it).

    A lot expiring on ``on_date`` is not written off. Empty input gives 0.
    """
    return sum(x["qty"] for x in lots if x["expiry"] < on_date)


def shelf_life_percent(made, expiry, on_date):
    """Percentage of total shelf life remaining on ``on_date``, rounded down.

    Total life is ``(expiry - made).days`` and remaining life
    ``(expiry - on_date).days``; the result is ``remaining * 100 // total`` limited
    to the range 0..100 (before ``made`` gives 100, after ``expiry`` gives 0).
    Raises ValueError if ``expiry`` is not after ``made``.
    """
    total = (expiry - made).days
    if total <= 0:
        raise ValueError("expiry must be after the manufacture date")
    remaining = (expiry - on_date).days
    pct = remaining * 100 // total
    return max(0, min(100, pct))


def expiry_from_months(made, months):
    """Last usable day for a product with a shelf life of ``months`` calendar months.

    The anniversary is ``made`` moved forward ``months`` months, keeping the day of
    month but limited to the last day of a shorter target month; the last usable
    day is the day before that anniversary. 2024-03-15 with 12 months gives
    2025-03-14. Raises ValueError if ``months < 1``.
    """
    if months < 1:
        raise ValueError("months must be >= 1")
    index = made.year * 12 + (made.month - 1) + months
    year, month = index // 12, index % 12 + 1
    day = min(made.day, calendar.monthrange(year, month)[1])
    return datetime.date(year, month, day) - datetime.timedelta(days=1)


def stock_by_week_left(lots, on_date):
    """Total units per week-of-remaining-life bucket, as a sorted list of pairs.

    The bucket of a lot is ``(expiry - on_date).days // 7`` with floor division:
    0 means 0-6 days remain, 1 means 7-13, and so on; expired lots fall in bucket
    -1 whatever their age. Lots with qty 0 are ignored. Returns ``(bucket, units)``
    sorted by bucket ascending; empty input gives [].
    """
    totals = {}
    for x in lots:
        if x["qty"] == 0:
            continue
        gap = (x["expiry"] - on_date).days
        bucket = gap // 7 if gap >= 0 else -1
        totals[bucket] = totals.get(bucket, 0) + x["qty"]
    return sorted(totals.items())


def jumped_queue_lots(lots):
    """Codes of lots that expire earlier than a lot received before them.

    Lot X is reported iff some other lot Y has ``Y.received < X.received`` and
    ``Y.expiry > X.expiry``, both strictly: such an X must be shipped ahead of the
    older Y under FEFO although plain first-in-first-out would ship Y first. Lots
    with equal received dates or equal expiry dates never trigger each other. The
    codes are returned sorted ascending without duplicates; empty input gives [].
    """
    flagged = set()
    for x in lots:
        for y in lots:
            if y["received"] < x["received"] and y["expiry"] > x["expiry"]:
                flagged.add(x["lot"])
                break
    return sorted(flagged)
