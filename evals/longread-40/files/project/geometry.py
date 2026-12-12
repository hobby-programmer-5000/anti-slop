"""Integer-grid geometry: axis-aligned rectangles and simple polygons.

Rectangles are 4-tuples (x0, y0, x1, y1) of integer cell coordinates. Both corners are
cells that belong to the rectangle, so (2, 3, 2, 3) is a single cell. The corners may be
given in any order. Polygons are sequences of (x, y) integer vertices in order, without
repeating the first vertex at the end. The y axis points up, so counter-clockwise means
positive signed area. Nothing here uses floating point.
"""
from math import gcd


def _norm_rect(rect):
    x0, y0, x1, y1 = rect
    return (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))


def rect_cell_count(rect):
    """Return the number of grid cells covered by a rectangle.

    Both corner cells are included, so (0, 0, 0, 0) covers 1 cell and (0, 0, 2, 1) covers 6.
    Corners may be in any order. Returns an int >= 1.
    """
    x0, y0, x1, y1 = _norm_rect(rect)
    return (x1 - x0 + 1) * (y1 - y0 + 1)


def rect_border_cells(rect):
    """Return how many cells of a rectangle lie on its outer ring.

    A cell is on the ring when it is in the first or last row or column. Rectangles that are
    one or two cells thick in either direction consist only of ring cells, so the result then
    equals rect_cell_count(rect). Otherwise it is 2 * (w + h) - 4 for width w and height h in
    cells. Returns an int >= 1.
    """
    x0, y0, x1, y1 = _norm_rect(rect)
    w = x1 - x0 + 1
    h = y1 - y0 + 1
    if w <= 2 or h <= 2:
        return w * h
    return 2 * (w + h) - 4


def rect_intersection(a, b):
    """Return the rectangle of cells shared by rectangles a and b, or None.

    Rectangles that share only a single edge column or row of cells do intersect (the result is
    one cell thick). Rectangles with no common cell, including ones that are merely adjacent,
    give None. The result is a normalised (x0, y0, x1, y1) tuple with x0 <= x1 and y0 <= y1.
    """
    ax0, ay0, ax1, ay1 = _norm_rect(a)
    bx0, by0, bx1, by1 = _norm_rect(b)
    x0 = max(ax0, bx0)
    y0 = max(ay0, by0)
    x1 = min(ax1, bx1)
    y1 = min(ay1, by1)
    if x0 > x1 or y0 > y1:
        return None
    return (x0, y0, x1, y1)


def rects_union_cell_count(rects):
    """Return the number of distinct cells covered by at least one rectangle.

    Overlapping cells are counted once. An empty sequence gives 0. Corner order inside each
    rectangle does not matter. Uses no per-cell storage, so very large coordinates are fine.
    """
    items = [_norm_rect(r) for r in rects]
    if not items:
        return 0
    # work with half-open spans [x0, x1 + 1) so adjacent rectangles do not overlap
    xs = sorted({r[0] for r in items} | {r[2] + 1 for r in items})
    total = 0
    for left, right in zip(xs, xs[1:]):
        spans = sorted((r[1], r[3] + 1) for r in items if r[0] <= left and r[2] + 1 >= right)
        covered = 0
        cur_start = cur_end = None
        for s, e in spans:
            if cur_end is None or s > cur_end:
                if cur_end is not None:
                    covered += cur_end - cur_start
                cur_start, cur_end = s, e
            elif e > cur_end:
                cur_end = e
        if cur_end is not None:
            covered += cur_end - cur_start
        total += covered * (right - left)
    return total


def bounding_rect(points):
    """Return the smallest rectangle (x0, y0, x1, y1) containing every (x, y) point.

    The result is inclusive on all sides, so one point gives (x, y, x, y). Raises ValueError
    when points is empty.
    """
    pts = list(points)
    if not pts:
        raise ValueError("bounding_rect needs at least one point")
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return (min(xs), min(ys), max(xs), max(ys))


def polygon_double_area(poly):
    """Return twice the signed area of a polygon as an int (shoelace formula).

    Positive for counter-clockwise vertex order (y up), negative for clockwise, 0 for fewer
    than three vertices or collinear vertices. Doubling keeps the result an exact integer.
    """
    n = len(poly)
    if n < 3:
        return 0
    s = 0
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        s += x1 * y2 - x2 * y1
    return s


def polygon_orientation(poly):
    """Return 'ccw', 'cw' or 'degenerate' for the vertex order of a polygon.

    The answer follows the sign of polygon_double_area: positive is 'ccw', negative is 'cw',
    zero (including fewer than three vertices) is 'degenerate'.
    """
    d = polygon_double_area(poly)
    if d > 0:
        return "ccw"
    if d < 0:
        return "cw"
    return "degenerate"


def polygon_boundary_points(poly):
    """Return the number of integer lattice points on the edges of a closed polygon.

    Every vertex counts once. An edge from (x1, y1) to (x2, y2) contributes
    gcd(|dx|, |dy|) points when the shared end vertex is not counted twice, so the total is
    the sum of those gcds over all edges. Returns 0 for an empty polygon and 1 for a single
    vertex. A two-vertex polygon is treated as one segment walked there and back.
    """
    n = len(poly)
    if n == 0:
        return 0
    if n == 1:
        return 1
    total = 0
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        total += gcd(abs(x2 - x1), abs(y2 - y1))
    if n == 2:
        return total // 2 + 1
    return total


def polygon_interior_points(poly):
    """Return the number of lattice points strictly inside a simple polygon.

    Uses Pick's theorem, I = A - B / 2 + 1, evaluated in integers as
    (2A - B + 2) / 2 where A is the area and B is polygon_boundary_points. Only valid for
    simple (non self-intersecting) polygons with at least three vertices; raises ValueError
    for fewer than three vertices or zero area.
    """
    if len(poly) < 3:
        raise ValueError("a polygon needs at least three vertices")
    d = abs(polygon_double_area(poly))
    if d == 0:
        raise ValueError("polygon has zero area")
    return (d - polygon_boundary_points(poly) + 2) // 2


def point_in_polygon(point, poly):
    """Return True when point lies inside a polygon or on its boundary.

    Points on an edge or equal to a vertex count as inside. Uses exact integer arithmetic
    with the even-odd rule, so self-intersecting polygons follow even-odd filling. Fewer than
    three vertices always gives False.
    """
    n = len(poly)
    if n < 3:
        return False
    px, py = point
    inside = False
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        cross = (x2 - x1) * (py - y1) - (y2 - y1) * (px - x1)
        if cross == 0 and min(x1, x2) <= px <= max(x1, x2) and min(y1, y2) <= py <= max(y1, y2):
            return True
        if (y1 > py) != (y2 > py):
            # edge straddles the horizontal line through the point; test which side of it
            if (cross > 0) == (y2 > y1):
                inside = not inside
    return inside
