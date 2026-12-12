"""Time-limited stock holds against on-hand inventory.

A hold is a dict with keys ``id`` (str), ``sku`` (str), ``qty`` (positive int units)
and ``expires_at`` (int, seconds on an arbitrary shared clock). A hold is live while
``now < expires_at`` and expired from the instant ``now == expires_at``. Functions
never mutate their inputs; they return new lists or dicts.
"""


def active_holds(holds, now):
    """Return the holds that are still live at ``now`` (seconds).

    A hold is live iff ``expires_at > now``; a hold whose ``expires_at`` equals
    ``now`` is already expired. The input order is preserved. Empty input gives [].
    """
    return [h for h in holds if h["expires_at"] > now]


def release_expired(holds, now):
    """Split ``holds`` into ``(kept, released)`` at time ``now`` (seconds).

    ``released`` holds those with ``expires_at <= now`` (expiry instant included),
    ``kept`` the rest. Both lists keep the input order. Empty input gives ([], []).
    """
    kept, released = [], []
    for h in holds:
        if h["expires_at"] <= now:
            released.append(h)
        else:
            kept.append(h)
    return kept, released


def available_to_promise(on_hand, holds, sku, now):
    """Units of ``sku`` that can still be promised at ``now``.

    Equals ``on_hand`` minus the quantity of live holds (``expires_at > now``) for
    ``sku``, never below 0. ``on_hand`` is a whole number of units. Holds for other
    SKUs are ignored.
    """
    held = sum(h["qty"] for h in holds if h["sku"] == sku and h["expires_at"] > now)
    return max(0, on_hand - held)


def can_reserve(on_hand, holds, sku, qty, now, safety_stock=0):
    """Tell whether ``qty`` units of ``sku`` may be held at ``now``.

    True iff ``qty > 0`` and ``qty <= available_to_promise - safety_stock``; taking
    exactly the remaining amount above the safety stock is allowed. Raises
    ValueError if ``safety_stock`` is negative.
    """
    if safety_stock < 0:
        raise ValueError("safety_stock must be >= 0")
    free = available_to_promise(on_hand, holds, sku, now) - safety_stock
    return qty > 0 and qty <= free


def extend_hold(hold, extra_seconds, created_at, max_lifetime):
    """Return a copy of ``hold`` with its expiry pushed back by ``extra_seconds``.

    The new ``expires_at`` is ``min(expires_at + extra_seconds, created_at +
    max_lifetime)``; all values are seconds. A hold is never shortened by this
    function: if it already expires after the cap, its expiry is left unchanged.
    Raises ValueError if ``extra_seconds`` is negative.
    """
    if extra_seconds < 0:
        raise ValueError("extra_seconds must be >= 0")
    cap = created_at + max_lifetime
    current = hold["expires_at"]
    if current >= cap:
        new_expiry = current
    else:
        new_expiry = min(current + extra_seconds, cap)
    out = dict(hold)
    out["expires_at"] = new_expiry
    return out


def partial_release(hold, release_qty):
    """Give back ``release_qty`` units of ``hold``.

    Returns a copy of the hold with ``qty`` reduced by ``release_qty``, or None
    when ``release_qty >= qty`` (the whole hold is gone; over-release is not an
    error). Raises ValueError if ``release_qty`` is not positive.
    """
    if release_qty <= 0:
        raise ValueError("release_qty must be positive")
    if release_qty >= hold["qty"]:
        return None
    out = dict(hold)
    out["qty"] = hold["qty"] - release_qty
    return out


def split_hold(hold, qty, new_id):
    """Split ``hold`` into two holds, returned as ``(first, second)``.

    ``first`` keeps the original id and gets ``hold['qty'] - qty`` units; ``second``
    has id ``new_id`` and ``qty`` units. Sku and expiry are copied to both. Raises
    ValueError unless ``0 < qty < hold['qty']`` (both parts must be non-empty).
    """
    if not 0 < qty < hold["qty"]:
        raise ValueError("qty must be between 0 and the hold quantity, exclusive")
    first = dict(hold)
    first["qty"] = hold["qty"] - qty
    second = dict(hold)
    second["id"] = new_id
    second["qty"] = qty
    return first, second


def remaining_minutes(hold, now):
    """Whole minutes left on ``hold`` at ``now`` (both in seconds), rounded up.

    A hold with 1 to 60 seconds left reports 1; 61 to 120 reports 2. An expired
    hold (``expires_at <= now``) reports 0.
    """
    left = hold["expires_at"] - now
    if left <= 0:
        return 0
    return -(-left // 60)


def grant_in_priority(requests, available):
    """Decide which hold requests are granted from ``available`` units.

    ``requests`` are dicts with ``id``, ``qty`` (positive int) and ``priority``
    (int, lower is served first). Requests are examined by ascending priority, ties
    by their position in the input. A request is granted whole or not at all; one
    that does not fit is skipped and later, smaller ones may still be granted.
    Returns the granted ids in the order they were examined.
    """
    order = sorted(range(len(requests)), key=lambda i: (requests[i]["priority"], i))
    left = available
    granted = []
    for i in order:
        want = requests[i]["qty"]
        if want <= left:
            granted.append(requests[i]["id"])
            left -= want
    return granted


def overcommitted_skus(on_hand, holds, now):
    """List the SKUs whose live holds exceed their stock, sorted alphabetically.

    ``on_hand`` maps sku to units; a sku missing from it counts as 0. A sku is
    reported iff the sum of its live holds (``expires_at > now``) is strictly
    greater than its on-hand units; equal quantities are not overcommitted.
    """
    held = {}
    for h in holds:
        if h["expires_at"] > now:
            held[h["sku"]] = held.get(h["sku"], 0) + h["qty"]
    return sorted(s for s, q in held.items() if q > on_hand.get(s, 0))
