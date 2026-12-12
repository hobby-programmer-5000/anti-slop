"""Sample quantiles under several named definitions.

Every function takes an unsorted numeric sequence and a probability (0..1) or percent
(0..100). The named methods are 'linear' (interpolates at position (n-1)*q, the common
default), 'hazen' (n*q - 0.5), 'weibull' ((n+1)*q - 1), and the non-interpolating or
step-style 'lower', 'higher', 'nearest' and 'midpoint', which all start from the linear
position. Positions are 0-based and clamped to the data range. Invalid input raises
ValueError.
"""
import math

_INTERPOLATING = {
    "linear": lambda n, q: (n - 1) * q,
    "hazen": lambda n, q: n * q - 0.5,
    "weibull": lambda n, q: (n + 1) * q - 1,
}
_STEP = ("lower", "higher", "nearest", "midpoint")


def method_names():
    """Return the supported method names as a tuple sorted alphabetically."""
    return tuple(sorted(list(_INTERPOLATING) + list(_STEP)))


def _position(n, q, method):
    if method in _INTERPOLATING:
        pos = _INTERPOLATING[method](n, q)
    elif method in _STEP:
        pos = (n - 1) * q
    else:
        raise ValueError("unknown method: %r" % (method,))
    return min(max(pos, 0.0), float(n - 1))


def _at(ordered, q, method):
    if not 0 <= q <= 1:
        raise ValueError("q must be within 0..1")
    pos = _position(len(ordered), q, method)
    lo = math.floor(pos)
    hi = math.ceil(pos)
    if method == "lower":
        return ordered[lo]
    if method == "higher":
        return ordered[hi]
    if method == "nearest":
        return ordered[round(pos)]
    if method == "midpoint":
        return (ordered[lo] + ordered[hi]) / 2
    return ordered[lo] + (pos - lo) * (ordered[hi] - ordered[lo])


def quantile(data, q, method="linear"):
    """Return the q-quantile (0 <= q <= 1) of data under the named method.

    For 'lower' and 'higher' the result is the data value at the floor or ceiling of the
    linear position. 'nearest' takes the value at the position rounded with Python's round
    (exact halves go to the even index, so position 2.5 gives index 2). 'midpoint' is the
    mean of the floor and ceiling values. Other methods interpolate linearly between the
    two neighbours. q = 0 gives the minimum and q = 1 the maximum for every method. Raises
    ValueError for empty data, q outside 0..1, or an unknown method.
    """
    if not data:
        raise ValueError("empty data")
    return _at(sorted(data), q, method)


def quantiles(data, probs, method="linear"):
    """Return quantile(data, p, method) for each p in probs, in the order given.

    probs may be empty (the result is then an empty list) but data may not be. Raises
    ValueError under the same conditions as quantile, even if probs is empty and the
    method is unknown.
    """
    if not data:
        raise ValueError("empty data")
    if method not in _INTERPOLATING and method not in _STEP:
        raise ValueError("unknown method: %r" % (method,))
    ordered = sorted(data)
    return [_at(ordered, p, method) for p in probs]


def percentile(data, p, method="linear"):
    """Return the p-th percentile, where p is in 0..100, as quantile(data, p / 100).

    Raises ValueError for p outside 0..100 (both ends allowed) besides the quantile errors.
    """
    if not 0 <= p <= 100:
        raise ValueError("p must be within 0..100")
    return quantile(data, p / 100, method)


def iqr(data, method="linear"):
    """Return the interquartile range: quantile 0.75 minus quantile 0.25 under method.

    Raises ValueError for empty data or an unknown method.
    """
    q1, q3 = quantiles(data, (0.25, 0.75), method)
    return q3 - q1


def five_number_summary(data, method="linear"):
    """Return (minimum, Q1, median, Q3, maximum) as a 5-tuple under the given method.

    Minimum and maximum are the exact extremes. Raises ValueError for empty data or an
    unknown method.
    """
    lo, q1, med, q3, hi = quantiles(data, (0, 0.25, 0.5, 0.75, 1), method)
    return (lo, q1, med, q3, hi)


def percent_rank(data, value):
    """Return the percentage (0..100) of data points that are less than or equal to value.

    Ties count in full, so the largest data value has percent rank 100 and a value below
    the minimum has 0. value need not be in data. Raises ValueError for empty data.
    """
    if not data:
        raise ValueError("empty data")
    return 100.0 * sum(1 for x in data if x <= value) / len(data)


def quartile_bin(data, value):
    """Return which quartile group (1 to 4) value falls in, using 'linear' quartiles.

    Group 1 is value <= Q1, group 2 is Q1 < value <= median, group 3 is median < value <=
    Q3 and group 4 is everything above Q3, so each upper edge belongs to the lower group.
    Raises ValueError for empty data.
    """
    q1, med, q3 = quantiles(data, (0.25, 0.5, 0.75))
    if value <= q1:
        return 1
    if value <= med:
        return 2
    if value <= q3:
        return 3
    return 4


def trimmed_mean(data, proportion):
    """Return the mean after removing floor(n * proportion) values from each end.

    proportion must satisfy 0 <= proportion < 0.5. The values are sorted before trimming,
    so the removed ones are the smallest and largest. Raises ValueError for empty data or an
    invalid proportion.
    """
    if not data or not 0 <= proportion < 0.5:
        raise ValueError("need data and 0 <= proportion < 0.5")
    cut = math.floor(len(data) * proportion)
    kept = sorted(data)[cut:len(data) - cut]
    return sum(kept) / len(kept)


def winsorize(data, lower_q, upper_q, method="linear"):
    """Return data with values below the lower_q quantile or above the upper_q quantile
    replaced by those quantile values; the original order is kept.

    Requires 0 <= lower_q <= upper_q <= 1. Raises ValueError for empty data, invalid
    quantile bounds, or an unknown method.
    """
    if not 0 <= lower_q <= upper_q <= 1:
        raise ValueError("need 0 <= lower_q <= upper_q <= 1")
    lo, hi = quantiles(data, (lower_q, upper_q), method)
    return [min(max(x, lo), hi) for x in data]


def weighted_quantile(data, weights, q):
    """Return the smallest data value whose cumulative weight reaches q of the total.

    Values are ordered ascending (equal values keep input order) and their weights are
    accumulated; the answer is the first value with cumulative weight >= q * total, so q = 0
    gives the minimum and q = 1 the largest value. No interpolation is done. Raises ValueError for empty data, a length mismatch, a negative
    weight, a zero total weight, or q outside 0..1.
    """
    if not data or len(data) != len(weights):
        raise ValueError("data and weights must be non-empty and equal length")
    if any(w < 0 for w in weights) or sum(weights) == 0:
        raise ValueError("weights must be >= 0 with a positive total")
    if not 0 <= q <= 1:
        raise ValueError("q must be within 0..1")
    target = q * sum(weights)
    running = 0.0
    pairs = sorted(zip(data, range(len(data))))
    for value, i in pairs:
        running += weights[i]
        if running >= target:
            return value
    return pairs[-1][0]
