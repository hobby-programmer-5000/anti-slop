"""Refund rules for an online shop: whether a purchase is still inside its return
window, how much of a subscription payment is refundable, which payment methods
a refund is returned to, restocking fees, and how far a purchase has been
refunded. Money is held as whole cents unless a function says it takes an
amount in major currency units; days are plain integer day numbers."""

from decimal import Decimal, ROUND_HALF_UP

from money import fee_cents


def restocking_fee(amount: Decimal, rate_bp: int) -> int:
    """Return the restocking fee, in cents, for an amount given in major currency units.

    `amount` is a Decimal in major units, e.g. Decimal("12.50") means 12.50
    dollars. An amount with more than two decimal places is rounded half up
    to a whole cent before the fee is taken.
    The fee is then computed at `rate_bp` basis points (100 bp = 1%) and
    returned in cents, rounded half up. Raises ValueError if the amount or the
    rate is negative.
    """
    rounded = amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return fee_cents(int(rounded), rate_bp)


def refund_window_open(purchase_day: int, today: int, window_days: int) -> bool:
    """Say whether a refund can still be requested.

    Days are integer day numbers. The window includes the last day: with a
    purchase on day 10 and a window of 30 days, day 40 is still open and day 41
    is closed. The purchase day itself is open. Returns False when `today` is
    before the purchase day. Raises ValueError if window_days is negative.
    """
    if window_days < 0:
        raise ValueError("window must not be negative")
    elapsed = today - purchase_day
    return 0 <= elapsed <= window_days


def prorated_refund_cents(paid_cents: int, used_days: int, total_days: int) -> int:
    """Return the refund, in cents, for the unused part of a prepaid period.

    The refund is paid * (total_days - used_days) / total_days, rounded down to
    a whole cent in the merchant's favour. used_days == total_days refunds 0 and
    used_days == 0 refunds the full amount. Raises ValueError if total_days is
    less than 1, used_days is negative or exceeds total_days, or paid_cents is
    negative.
    """
    if total_days < 1 or used_days < 0 or used_days > total_days or paid_cents < 0:
        raise ValueError("invalid refund period")
    return paid_cents * (total_days - used_days) // total_days


def net_refund_cents(paid_cents: int, fee_rate_bp: int) -> int:
    """Return the cents handed back after a percentage handling fee is withheld.

    The fee is taken on `paid_cents` (already in cents) at `fee_rate_bp` basis
    points, rounded half up, and subtracted from it. A rate of 10000 bp returns
    0. Raises ValueError if the amount is negative or the rate is negative or
    above 10000.
    """
    if fee_rate_bp > 10000:
        raise ValueError("rate above 100%")
    return paid_cents - fee_cents(paid_cents, fee_rate_bp)


def shipping_adjusted_refund(items_cents: int, shipping_cents: int, restock_rate_bp: int,
                             include_shipping: bool) -> int:
    """Return the total refund in cents for returned goods.

    A restocking fee at `restock_rate_bp` basis points (rounded half up) is
    taken on the item total only, never on shipping. Shipping is added back in
    full only when `include_shipping` is true. The result is items minus the fee
    plus the optional shipping. Raises ValueError if the rate is above 10000 or
    any cent amount is negative.
    """
    if restock_rate_bp > 10000 or shipping_cents < 0:
        raise ValueError("invalid rate or shipping")
    refund = items_cents - fee_cents(items_cents, restock_rate_bp)
    return refund + shipping_cents if include_shipping else refund


def split_refund(refund_cents: int, captures: list) -> list:
    """Spread a refund over the payment methods used, newest capture first.

    `captures` is a list of (method, captured_cents) pairs in the order they
    were captured, oldest first. The refund is returned to the most recent
    capture first, up to what that capture holds, then to the one before it, and
    so on. Methods that receive 0 are left out. The result is a list of (method,
    cents) pairs in newest-first order. Raises ValueError if the refund is
    negative or exceeds the total captured.
    """
    if refund_cents < 0 or refund_cents > sum(c for _, c in captures):
        raise ValueError("refund outside the captured total")
    result = []
    left = refund_cents
    for method, captured in reversed(captures):
        take = min(left, captured)
        if take > 0:
            result.append((method, take))
        left -= take
    return result


def refund_status(refunded_cents: int, paid_cents: int) -> str:
    """Classify a purchase as "none", "partial" or "full" refunded.

    "none" when nothing was refunded, "full" when the refunded amount equals the
    paid amount, otherwise "partial". A purchase of 0 cents with 0 refunded is
    "none". Raises ValueError if either amount is negative or the refunded
    amount exceeds the paid amount.
    """
    if refunded_cents < 0 or paid_cents < 0 or refunded_cents > paid_cents:
        raise ValueError("invalid refund amounts")
    if refunded_cents == 0:
        return "none"
    return "full" if refunded_cents == paid_cents else "partial"


def remaining_refundable(paid_cents: int, refunds: list) -> int:
    """Return the cents that can still be refunded on a purchase.

    This is the paid amount minus the sum of all earlier refunds (each a
    non-negative number of cents); an empty list leaves the full amount.
    Raises ValueError if any refund is negative or the refunds together exceed
    the paid amount.
    """
    if any(r < 0 for r in refunds):
        raise ValueError("negative refund")
    left = paid_cents - sum(refunds)
    if left < 0:
        raise ValueError("refunds exceed the paid amount")
    return left


def inclusive_day_span(start_day: int, end_day: int) -> int:
    """Count the calendar days from start_day to end_day, counting both endpoints.

    Days are integer day numbers, so the same day twice gives 1 and day 5 to day
    9 gives 5. Used for how many days a refund claim stayed open. Raises
    ValueError if end_day is before start_day.
    """
    if end_day < start_day:
        raise ValueError("end before start")
    return end_day - start_day + 1
