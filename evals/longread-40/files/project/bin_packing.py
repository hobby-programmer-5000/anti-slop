"""Packing shipment items into boxes of one fixed capacity.

Item sizes and capacities are positive integers in the same unit (for example cubic
centimetres). Packings are returned as lists of boxes, where each box is a list of
0-based indexes into the input ``sizes`` list; boxes are numbered in the order they
were opened and indexes inside a box are in the order the items were placed. An item
whose size equals the remaining space fits exactly.
"""


def _check(sizes, capacity):
    if capacity <= 0:
        raise ValueError("capacity must be positive")
    for s in sizes:
        if s <= 0:
            raise ValueError("item sizes must be positive")
        if s > capacity:
            raise ValueError("item larger than capacity")


def first_fit(sizes, capacity):
    """Pack items in input order, each into the first open box with room.

    An item fits when ``load + size <= capacity``. A new box is opened only when no
    existing box fits. Raises ValueError for non-positive capacity, a non-positive
    size, or a size above capacity. Empty input gives [].
    """
    _check(sizes, capacity)
    boxes, loads = [], []
    for i, s in enumerate(sizes):
        for b, load in enumerate(loads):
            if load + s <= capacity:
                boxes[b].append(i)
                loads[b] += s
                break
        else:
            boxes.append([i])
            loads.append(s)
    return boxes


def best_fit(sizes, capacity):
    """Pack items in input order, each into the fullest box that still fits it.

    Among boxes with ``load + size <= capacity`` the one leaving the least free
    space wins; equal candidates go to the box opened earliest. A new box is opened
    only if none fits. Same errors as ``first_fit``.
    """
    _check(sizes, capacity)
    boxes, loads = [], []
    for i, s in enumerate(sizes):
        best = -1
        for b, load in enumerate(loads):
            if load + s <= capacity and (best < 0 or load > loads[best]):
                best = b
        if best < 0:
            boxes.append([i])
            loads.append(s)
        else:
            boxes[best].append(i)
            loads[best] += s
    return boxes


def next_fit(sizes, capacity):
    """Pack items in input order, only ever considering the most recent box.

    If the item does not fit the newest box (``load + size > capacity``), a new box
    is opened and earlier boxes are never revisited. Same errors as ``first_fit``.
    """
    _check(sizes, capacity)
    boxes, load = [], 0
    for i, s in enumerate(sizes):
        if boxes and load + s <= capacity:
            boxes[-1].append(i)
            load += s
        else:
            boxes.append([i])
            load = s
    return boxes


def first_fit_decreasing(sizes, capacity):
    """First-fit after sorting items by size, largest first.

    Equal sizes are placed in ascending input-index order. The indexes in the
    result still refer to positions in the original ``sizes`` list. Same errors as
    ``first_fit``.
    """
    _check(sizes, capacity)
    order = sorted(range(len(sizes)), key=lambda i: (-sizes[i], i))
    boxes, loads = [], []
    for i in order:
        s = sizes[i]
        for b, load in enumerate(loads):
            if load + s <= capacity:
                boxes[b].append(i)
                loads[b] += s
                break
        else:
            boxes.append([i])
            loads.append(s)
    return boxes


def first_fit_limited(sizes, capacity, max_items):
    """First-fit where a box also holds at most ``max_items`` items (inclusive).

    A box with ``max_items`` items is full even if space remains. Raises
    ValueError if ``max_items < 1`` or for the errors of ``first_fit``.
    """
    _check(sizes, capacity)
    if max_items < 1:
        raise ValueError("max_items must be >= 1")
    boxes, loads = [], []
    for i, s in enumerate(sizes):
        for b, load in enumerate(loads):
            if load + s <= capacity and len(boxes[b]) < max_items:
                boxes[b].append(i)
                loads[b] += s
                break
        else:
            boxes.append([i])
            loads.append(s)
    return boxes


def box_loads(boxes, sizes):
    """Total size packed in each box, in box order.

    ``boxes`` is a packing as returned by the packers above and ``sizes`` the
    original list. An empty box counts 0. Empty ``boxes`` gives [].
    """
    return [sum(sizes[i] for i in box) for box in boxes]


def fill_percent(loads, capacity):
    """Whole-number fill percentage of each box, rounded half up.

    Computed exactly with integers as ``floor(load * 100 / capacity + 1/2)``; a
    load of exactly half a percent rounds up to the next percent. Raises
    ValueError if ``capacity <= 0`` or a load is negative or above capacity.
    """
    if capacity <= 0:
        raise ValueError("capacity must be positive")
    out = []
    for load in loads:
        if load < 0 or load > capacity:
            raise ValueError("load outside 0..capacity")
        out.append((load * 200 + capacity) // (2 * capacity))
    return out


def min_boxes_bound(sizes, capacity):
    """Lower bound on the number of boxes any packing needs.

    Equals the total size divided by ``capacity``, rounded up; 0 for empty input.
    Raises ValueError if ``capacity <= 0``. Sizes are not range-checked.
    """
    if capacity <= 0:
        raise ValueError("capacity must be positive")
    return -(-sum(sizes) // capacity)


def smallest_box(total_size, catalog):
    """Name of the smallest catalog box that can hold ``total_size`` in one piece.

    ``catalog`` is a list of ``(name, capacity)``. A box qualifies when
    ``capacity >= total_size`` (an exact fit qualifies). The qualifying box with
    the smallest capacity wins; equal capacities go to the earlier catalog entry.
    Returns None when nothing qualifies. Raises ValueError if ``total_size < 0``.
    """
    if total_size < 0:
        raise ValueError("total_size must be >= 0")
    best = None
    for name, cap in catalog:
        if cap >= total_size and (best is None or cap < best[1]):
            best = (name, cap)
    return None if best is None else best[0]
