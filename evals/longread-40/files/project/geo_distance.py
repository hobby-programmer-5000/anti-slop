"""Great-circle distances, bearings and simple route helpers on a spherical Earth.

Points are given as (latitude, longitude) pairs, or as separate lat/lon arguments, in decimal
degrees. Latitude is positive north, longitude is positive east. Distances are kilometres on a
sphere of radius EARTH_RADIUS_KM, bearings are compass degrees clockwise from true north.
"""
from math import asin, atan2, cos, degrees, radians, sin, sqrt

EARTH_RADIUS_KM = 6371.0088

_NAMES_16 = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
             "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]


def _check_point(lat, lon):
    if not -90.0 <= lat <= 90.0:
        raise ValueError("latitude out of range: %r" % (lat,))
    if not -180.0 <= lon <= 180.0:
        raise ValueError("longitude out of range: %r" % (lon,))


def _wrap_lon(lon):
    return (lon + 540.0) % 360.0 - 180.0


def lon_delta(lon1, lon2):
    """Return the signed shortest longitude change from lon1 to lon2, in degrees.

    The result lies in [-180, 180): positive means moving east, and two longitudes exactly
    180 degrees apart give -180.0. Inputs may be any real numbers (they are not range checked),
    so 350 to 10 gives 20.0.
    """
    return (lon2 - lon1 + 540.0) % 360.0 - 180.0


def haversine_km(lat1, lon1, lat2, lon2):
    """Return the great-circle distance between two points in kilometres.

    Uses the haversine formula with radius EARTH_RADIUS_KM. Latitudes must be in [-90, 90]
    and longitudes in [-180, 180] (both inclusive); otherwise ValueError is raised. Identical
    points give 0.0 and antipodal points give pi * EARTH_RADIUS_KM.
    """
    _check_point(lat1, lon1)
    _check_point(lat2, lon2)
    p1, p2 = radians(lat1), radians(lat2)
    dphi = p2 - p1
    dlam = radians(lon2 - lon1)
    a = sin(dphi / 2) ** 2 + cos(p1) * cos(p2) * sin(dlam / 2) ** 2
    return 2 * EARTH_RADIUS_KM * asin(min(1.0, sqrt(a)))


def initial_bearing(lat1, lon1, lat2, lon2):
    """Return the compass bearing in degrees to leave point 1 on the way to point 2.

    The value is in [0, 360); due north is 0.0, east 90.0, south 180.0, west 270.0. When the
    two points are identical the bearing is undefined and 0.0 is returned. Coordinates are
    range checked as in haversine_km.
    """
    _check_point(lat1, lon1)
    _check_point(lat2, lon2)
    p1, p2 = radians(lat1), radians(lat2)
    dlam = radians(lon2 - lon1)
    y = sin(dlam) * cos(p2)
    x = cos(p1) * sin(p2) - sin(p1) * cos(p2) * cos(dlam)
    b = degrees(atan2(y, x)) % 360.0
    if b >= 360.0:
        b = 0.0
    return b


def final_bearing(lat1, lon1, lat2, lon2):
    """Return the compass bearing in degrees at which a path from point 1 arrives at point 2.

    Defined as the reverse of the initial bearing from point 2 back to point 1, so the value
    is in [0, 360). Identical points give 180.0 because the undefined initial bearing is 0.0.
    """
    back = initial_bearing(lat2, lon2, lat1, lon1)
    return (back + 180.0) % 360.0


def destination_point(lat, lon, bearing_deg, distance_km):
    """Return the (lat, lon) reached by travelling distance_km along a great circle.

    Travel starts at (lat, lon) heading bearing_deg (any real number, wrapped modulo 360).
    The returned longitude is normalised to [-180, 180). Raises ValueError for an invalid
    start point or a negative distance. A distance of 0 returns the start point.
    """
    _check_point(lat, lon)
    if distance_km < 0:
        raise ValueError("distance must be non-negative")
    p1 = radians(lat)
    lam1 = radians(lon)
    theta = radians(bearing_deg)
    delta = distance_km / EARTH_RADIUS_KM
    s = sin(p1) * cos(delta) + cos(p1) * sin(delta) * cos(theta)
    p2 = asin(max(-1.0, min(1.0, s)))
    lam2 = lam1 + atan2(sin(theta) * sin(delta) * cos(p1), cos(delta) - sin(p1) * sin(p2))
    return (degrees(p2), _wrap_lon(degrees(lam2)))


def midpoint(lat1, lon1, lat2, lon2):
    """Return the (lat, lon) halfway along the great circle between two points.

    The longitude is normalised to [-180, 180). Coordinates are range checked as in
    haversine_km. Identical points return that point.
    """
    _check_point(lat1, lon1)
    _check_point(lat2, lon2)
    p1, p2 = radians(lat1), radians(lat2)
    dlam = radians(lon2 - lon1)
    bx = cos(p2) * cos(dlam)
    by = cos(p2) * sin(dlam)
    pm = atan2(sin(p1) + sin(p2), sqrt((cos(p1) + bx) ** 2 + by ** 2))
    lm = radians(lon1) + atan2(by, cos(p1) + bx)
    return (degrees(pm), _wrap_lon(degrees(lm)))


def compass_point(bearing_deg, points=16):
    """Return the name of the compass point nearest to a bearing.

    points selects the rose: 4 (N, E, S, W), 8 (adds NE, SE, SW, NW) or 16 (adds NNE, ENE and
    so on); any other value raises ValueError. The bearing is wrapped modulo 360, so -90 is W.
    Each name covers a sector centred on its heading; a bearing exactly on the boundary
    between two sectors belongs to the clockwise neighbour (11.25 is NNE on the 16 rose, 45
    is E on the 4 rose), and 348.75 up to 360 is N again.
    """
    if points not in (4, 8, 16):
        raise ValueError("points must be 4, 8 or 16")
    step = 360.0 / points
    idx = int((bearing_deg % 360.0) / step + 0.5) % points
    return _NAMES_16[idx * (16 // points)]


def cross_track_km(point, start, end):
    """Return the signed distance in kilometres from point to the great circle start->end.

    Each argument is a (lat, lon) pair. The result is positive when the point lies to the
    right of the path when travelling from start towards end, negative when to the left, and
    0.0 when on the circle. The distance is measured perpendicular to the circle, not to the
    segment, so points beyond either end are still measured against the extended circle.
    """
    d13 = haversine_km(start[0], start[1], point[0], point[1]) / EARTH_RADIUS_KM
    t13 = radians(initial_bearing(start[0], start[1], point[0], point[1]))
    t12 = radians(initial_bearing(start[0], start[1], end[0], end[1]))
    s = sin(d13) * sin(t13 - t12)
    return asin(max(-1.0, min(1.0, s))) * EARTH_RADIUS_KM


def path_length_km(points):
    """Return the total length in kilometres of a route through (lat, lon) points.

    Legs are great-circle distances between consecutive points in the given order; the route
    is not closed. Fewer than two points give 0.0.
    """
    pts = list(points)
    total = 0.0
    for a, b in zip(pts, pts[1:]):
        total += haversine_km(a[0], a[1], b[0], b[1])
    return total


def within_radius(center, points, radius_km):
    """Return 0-based indices of points no farther than radius_km from center.

    Distance equal to radius_km is included. The indices are ordered by increasing distance,
    and points at exactly the same distance keep their original order. center and each point
    are (lat, lon) pairs. Raises ValueError when radius_km is negative.
    """
    if radius_km < 0:
        raise ValueError("radius must be non-negative")
    hits = []
    for i, p in enumerate(points):
        d = haversine_km(center[0], center[1], p[0], p[1])
        if d <= radius_km:
            hits.append((d, i))
    hits.sort()
    return [i for _, i in hits]
