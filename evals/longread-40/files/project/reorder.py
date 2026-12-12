"""Reorder points, order quantities and stock classification for replenishment.

Quantities are whole units. Demand is expressed per week (7 days) so that all
arithmetic can stay in exact integers; money is in cents. Inventory position means
``on_hand + on_order - backorders``. Functions never mutate their inputs and raise
ValueError for negative quantities unless stated otherwise.
"""
import math


def _nonneg(*values):
    for v in values:
        if v < 0:
            raise ValueError("values must be >= 0")


def reorder_point(weekly_demand, lead_time_days, safety_stock):
    """Reorder point in units: expected lead-time demand plus safety stock.

    Expected lead-time demand is ``weekly_demand * lead_time_days / 7`` rounded up
    to a whole unit, then ``safety_stock`` is added. Example: 10 per week over 3
    days is 4.28..., so 5 units, plus safety stock. Raises ValueError on negative
    inputs.
    """
    _nonneg(weekly_demand, lead_time_days, safety_stock)
    return -(-(weekly_demand * lead_time_days) // 7) + safety_stock


def safety_stock(z_tenths, daily_sigma, lead_time_days):
    """Safety stock in units from a service-level z-score.

    ``z_tenths`` is z times ten (16 means z = 1.6). The result is the smallest
    integer not below ``z * daily_sigma * sqrt(lead_time_days)``, computed exactly
    with integer arithmetic. ``daily_sigma`` is a whole number of units per day.
    Returns 0 if any argument is 0. Raises ValueError on negative inputs.
    """
    _nonneg(z_tenths, daily_sigma, lead_time_days)
    n = z_tenths * z_tenths * daily_sigma * daily_sigma * lead_time_days
    k = math.isqrt(n // 100)
    if 100 * k * k < n:
        k += 1
    return k


def inventory_position(on_hand, on_order, backorders):
    """Inventory position: ``on_hand + on_order - backorders``.

    May be negative when backorders exceed supply. Raises ValueError if any
    argument is negative.
    """
    _nonneg(on_hand, on_order, backorders)
    return on_hand + on_order - backorders


def needs_reorder(on_hand, on_order, backorders, reorder_point_units):
    """True when the inventory position is at or below the reorder point.

    The comparison is inclusive: a position exactly equal to ``reorder_point_units``
    triggers a reorder. Raises ValueError for negative stock arguments.
    """
    return inventory_position(on_hand, on_order, backorders) <= reorder_point_units


def order_up_to(on_hand, on_order, backorders, target_level):
    """Quantity to order to bring the inventory position up to ``target_level``.

    Equals ``target_level - position`` and is 0 when the position already meets or
    exceeds the target. Raises ValueError for negative stock arguments.
    """
    position = inventory_position(on_hand, on_order, backorders)
    return max(0, target_level - position)


def eoq(annual_demand, order_cost_cents, holding_cents_per_unit_year):
    """Economic order quantity in units, rounded to the nearest whole unit.

    The unrounded value is ``sqrt(2 * D * S / H)`` with D annual units, S the cost
    of one order in cents and H the yearly holding cost per unit in cents. Rounding
    uses Python ``round`` (exact halves go to the even integer). A positive demand
    never returns less than 1; zero demand returns 0. Raises ValueError if H is
    not positive or D or S is negative.
    """
    if holding_cents_per_unit_year <= 0:
        raise ValueError("holding cost must be positive")
    _nonneg(annual_demand, order_cost_cents)
    if annual_demand == 0:
        return 0
    q = round(math.sqrt(2 * annual_demand * order_cost_cents / holding_cents_per_unit_year))
    return max(1, q)


def round_up_to_pack(qty, pack_size):
    """Smallest multiple of ``pack_size`` that is at least ``qty``.

    0 stays 0 and an exact multiple is unchanged. Raises ValueError if
    ``pack_size < 1`` or ``qty < 0``.
    """
    if pack_size < 1:
        raise ValueError("pack_size must be >= 1")
    _nonneg(qty)
    return -(-qty // pack_size) * pack_size


def purchase_quantity(needed, moq, pack_size):
    """Quantity to actually buy given a minimum order and a pack size.

    Returns 0 when ``needed <= 0``. Otherwise the amount is raised to ``moq`` if
    smaller, and then rounded up to a multiple of ``pack_size``; so a ``moq`` that
    is not a pack multiple is itself rounded up. Raises ValueError if ``moq < 0``
    or ``pack_size < 1``.
    """
    if moq < 0 or pack_size < 1:
        raise ValueError("moq must be >= 0 and pack_size >= 1")
    if needed <= 0:
        return 0
    return round_up_to_pack(max(needed, moq), pack_size)


def days_of_cover(on_hand, weekly_demand):
    """Whole days of stock left, rounded down: ``on_hand * 7 // weekly_demand``.

    Returns None when ``weekly_demand`` is 0 (no demand, unlimited cover). Raises
    ValueError on negative inputs.
    """
    _nonneg(on_hand, weekly_demand)
    if weekly_demand == 0:
        return None
    return on_hand * 7 // weekly_demand


def abc_classes(annual_values):
    """Classify items A, B or C by annual consumption value.

    Items are ranked by value descending (ties by input position). An item is
    "A" if the cumulative value of the items ranked *before* it is strictly less
    than 80% of the total, "B" if strictly less than 95%, otherwise "C". The first
    ranked item is therefore always "A" when the total is positive. If the total
    is 0 every item is "C". Returns the classes in input order; empty input gives
    []. Raises ValueError on a negative value.
    """
    _nonneg(*annual_values)
    total = sum(annual_values)
    out = [None] * len(annual_values)
    order = sorted(range(len(annual_values)), key=lambda i: (-annual_values[i], i))
    before = 0
    for i in order:
        if total == 0:
            out[i] = "C"
        elif before * 100 < 80 * total:
            out[i] = "A"
        elif before * 100 < 95 * total:
            out[i] = "B"
        else:
            out[i] = "C"
        before += annual_values[i]
    return out
