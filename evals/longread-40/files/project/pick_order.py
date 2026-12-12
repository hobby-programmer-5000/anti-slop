"""Ordering warehouse picks along aisles and bins.

A location is a tuple ``(aisle, bin)`` of ints. Aisles are 1-based and run from the
front of the building to the back; bins are 1-based positions counted from the front
end of their aisle. Position ``(0, 0)`` is the depot at the front of the building.
Distances are whole centimetres. Pick lines are dicts with ``aisle``, ``bin``,
``sku`` and ``qty``.
"""


def serpentine_order(locations):
    """Sort ``(aisle, bin)`` locations into an S-shaped walking order.

    Aisles are visited in ascending order. Odd-numbered aisles are walked from low
    bin to high bin, even-numbered aisles from high bin to low bin. Duplicate
    locations are kept and stay in their input order. Empty input gives [].
    """
    return sorted(locations, key=lambda loc: (loc[0], loc[1] if loc[0] % 2 == 1 else -loc[1]))


def leg_distance_cm(a, b, bin_pitch_cm, aisle_pitch_cm):
    """Walking distance in cm from location ``a`` to location ``b``.

    Inside one aisle the distance is ``|bin_a - bin_b| * bin_pitch_cm``. Between
    different aisles the picker leaves ``a`` towards the front end of its aisle,
    crosses, and walks to ``b``: ``(bin_a + bin_b) * bin_pitch_cm +
    |aisle_a - aisle_b| * aisle_pitch_cm``. Raises ValueError if either pitch is
    negative.
    """
    if bin_pitch_cm < 0 or aisle_pitch_cm < 0:
        raise ValueError("pitches must be >= 0")
    (aa, ab), (ba, bb) = a, b
    if aa == ba:
        return abs(ab - bb) * bin_pitch_cm
    return (ab + bb) * bin_pitch_cm + abs(aa - ba) * aisle_pitch_cm


def route_length_cm(locations, bin_pitch_cm, aisle_pitch_cm):
    """Total walking distance in cm for visiting ``locations`` in the given order.

    The walk starts at the depot ``(0, 0)`` and ends at the last location; there is
    no return leg. Each leg uses ``leg_distance_cm``. Empty input gives 0.
    """
    total = 0
    here = (0, 0)
    for loc in locations:
        total += leg_distance_cm(here, loc, bin_pitch_cm, aisle_pitch_cm)
        here = loc
    return total


def end_side(locations):
    """Where a serpentine walk over ``locations`` leaves the picker.

    Returns "back" if the highest aisle that holds a pick is odd (that aisle is
    walked towards its high-bin end), "front" if it is even. Empty input returns
    "front" because the picker never leaves the depot.
    """
    if not locations:
        return "front"
    last_aisle = max(aisle for aisle, _ in locations)
    return "back" if last_aisle % 2 == 1 else "front"


def zone_of(aisle, zone_size):
    """1-based zone number of ``aisle`` when zones are ``zone_size`` aisles wide.

    Aisles 1..zone_size are zone 1, the next ``zone_size`` aisles zone 2, and so
    on. Raises ValueError if ``aisle < 1`` or ``zone_size < 1``.
    """
    if aisle < 1 or zone_size < 1:
        raise ValueError("aisle and zone_size must be >= 1")
    return (aisle - 1) // zone_size + 1


def build_waves(lines, max_units):
    """Group consecutive pick ``lines`` into waves of at most ``max_units`` units.

    Lines are taken in order; a new wave starts when adding a line would push the
    wave's summed ``qty`` above ``max_units`` (a wave totalling exactly
    ``max_units`` is allowed). Lines are never reordered or split. Raises
    ValueError if any single line has ``qty > max_units`` or ``qty < 1``. Empty
    input gives [].
    """
    waves = []
    current = []
    load = 0
    for line in lines:
        q = line["qty"]
        if q < 1 or q > max_units:
            raise ValueError("line quantity outside 1..max_units")
        if current and load + q > max_units:
            waves.append(current)
            current, load = [], 0
        current.append(line)
        load += q
    if current:
        waves.append(current)
    return waves


def merge_same_slot(lines):
    """Merge pick lines that share aisle, bin and sku.

    The result has one line per distinct ``(aisle, bin, sku)``, with ``qty``
    summed, positioned where that key first appeared in the input. Returned lines
    are new dicts; the inputs are not modified.
    """
    merged = {}
    for line in lines:
        key = (line["aisle"], line["bin"], line["sku"])
        if key in merged:
            merged[key]["qty"] += line["qty"]
        else:
            merged[key] = dict(line)
    return list(merged.values())


def rank_orders(orders):
    """Order customer orders for picking.

    Each order is a dict with ``id`` (str), ``due`` (int seconds, earlier first) and
    ``lines`` (list). Sort by ``due`` ascending; ties go to the order with more
    lines first; remaining ties by ``id`` ascending. Returns a list of ids.
    """
    ranked = sorted(orders, key=lambda o: (o["due"], -len(o["lines"]), o["id"]))
    return [o["id"] for o in ranked]


def estimate_minutes(route_cm, walk_cm_per_s, line_count, seconds_per_line):
    """Estimated picking time in whole minutes.

    Walking seconds are ``route_cm / walk_cm_per_s``; handling seconds are
    ``line_count * seconds_per_line``. The total is converted to minutes and
    rounded to the nearest integer with exact halves going to the even integer
    (Python ``round``). Raises ValueError if ``walk_cm_per_s <= 0``.
    """
    if walk_cm_per_s <= 0:
        raise ValueError("walk_cm_per_s must be positive")
    seconds = route_cm / walk_cm_per_s + line_count * seconds_per_line
    return round(seconds / 60)


def split_by_zone(locations, zone_size):
    """Group ``(aisle, bin)`` locations by zone and sort each group serpentine.

    Zones come from ``zone_of(aisle, zone_size)``. The result is a list of
    ``(zone, locations)`` pairs in ascending zone order; zones without picks are
    omitted. Within a zone, ``serpentine_order`` applies. Raises ValueError for
    an invalid aisle or ``zone_size``. Empty input gives [].
    """
    groups = {}
    for loc in locations:
        groups.setdefault(zone_of(loc[0], zone_size), []).append(loc)
    return [(z, serpentine_order(groups[z])) for z in sorted(groups)]
