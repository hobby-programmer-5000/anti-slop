"""Rolling statistics over time-stamped measurements.

A series is a list of (t, value) pairs with t in seconds, in non-decreasing time order
(equal timestamps are allowed). Windows are defined by duration, not by point count: the
window of point i covers the points up to and including index i whose timestamp lies in the
half-open interval (t_i - width, t_i], so a point exactly width seconds older is excluded.
Also provided are step-function averaging, exponential smoothing for irregular spacing,
resampling, gap and session detection, and rates of change. Invalid input raises ValueError.
"""
import bisect
import math


def _check(points):
    for a, b in zip(points, points[1:]):
        if b[0] < a[0]:
            raise ValueError("timestamps must not decrease")


def _windows(points, width):
    # yield (t, values) for each point, values being the window contents
    if width <= 0:
        raise ValueError("width must be positive")
    _check(points)
    start = 0
    for i, (t, _) in enumerate(points):
        while points[start][0] <= t - width:
            start += 1
        yield t, [v for _, v in points[start:i + 1]]


def rolling_mean(points, width):
    """Return [(t, mean)] with the mean of each point's window (width in seconds).

    The window is (t - width, t] over earlier-or-equal indices; the point itself is always
    included. Raises ValueError if width <= 0 or timestamps decrease. Empty input gives [].
    """
    return [(t, math.fsum(vs) / len(vs)) for t, vs in _windows(points, width)]


def rolling_max(points, width):
    """Return [(t, maximum)] over each point's window, using the same window as rolling_mean.

    Raises ValueError if width <= 0 or timestamps decrease. Empty input gives [].
    """
    return [(t, max(vs)) for t, vs in _windows(points, width)]


def rolling_std(points, width):
    """Return [(t, s)] where s is the sample standard deviation (divisor n - 1) of the window.

    A window holding fewer than 2 points yields None for s. Same window as rolling_mean.
    Raises ValueError if width <= 0 or timestamps decrease.
    """
    out = []
    for t, vs in _windows(points, width):
        n = len(vs)
        if n < 2:
            out.append((t, None))
            continue
        mean = math.fsum(vs) / n
        out.append((t, math.sqrt(math.fsum((v - mean) ** 2 for v in vs) / (n - 1))))
    return out


def time_weighted_mean(points, start, end):
    """Return the mean of the series treated as a step function over [start, end].

    The value at time x is the value of the latest point with t <= x (a later point wins
    among equal timestamps) and each value is weighted by how long it holds inside the
    interval. A point stamped exactly at end has no weight. Raises ValueError if start >=
    end, if the series is empty, if the first point is later than start, or if timestamps
    decrease.
    """
    _check(points)
    if start >= end or not points or points[0][0] > start:
        raise ValueError("need start < end and a point at or before start")
    times = [t for t, _ in points]
    idx = bisect.bisect_right(times, start) - 1
    current = points[idx][1]
    pos = start
    total = 0.0
    for t, v in points[idx + 1:]:
        if t >= end:
            break
        total += current * (t - pos)
        pos = t
        current = v
    total += current * (end - pos)
    return total / (end - start)


def ewma(points, half_life):
    """Return [(t, s)] exponentially smoothed values for irregularly spaced points.

    The first smoothed value equals the first observation. For each later point, with dt
    seconds since the previous point, alpha = 1 - 0.5 ** (dt / half_life) and s = s_prev +
    alpha * (value - s_prev). A zero gap gives alpha 0, so that observation leaves s
    unchanged. Raises ValueError if half_life <= 0 or timestamps decrease.
    """
    if half_life <= 0:
        raise ValueError("half_life must be positive")
    _check(points)
    out = []
    for i, (t, v) in enumerate(points):
        if i == 0:
            s = v
        else:
            alpha = 1 - 0.5 ** ((t - points[i - 1][0]) / half_life)
            s = out[-1][1] + alpha * (v - out[-1][1])
        out.append((t, s))
    return out


def resample_last(points, step, origin=0):
    """Return [(bucket_start, value)] keeping the last value seen in each time bucket.

    Bucket k covers [origin + k * step, origin + (k + 1) * step); a point exactly on a
    boundary belongs to the later bucket. Only non-empty buckets appear, in ascending order.
    Raises ValueError if step <= 0, if any timestamp is before origin, or if timestamps
    decrease.
    """
    if step <= 0:
        raise ValueError("step must be positive")
    _check(points)
    buckets = {}
    for t, v in points:
        if t < origin:
            raise ValueError("timestamp before origin")
        buckets[(t - origin) // step] = v
    return [(origin + k * step, v) for k, v in sorted(buckets.items())]


def find_gaps(points, max_gap):
    """Return [(t_before, t_after)] for consecutive points more than max_gap seconds apart.

    A gap exactly equal to max_gap is not reported. Raises ValueError if max_gap < 0 or
    timestamps decrease.
    """
    if max_gap < 0:
        raise ValueError("max_gap must not be negative")
    _check(points)
    return [(a[0], b[0]) for a, b in zip(points, points[1:]) if b[0] - a[0] > max_gap]


def split_sessions(points, idle_gap):
    """Split the series into sessions; a gap of idle_gap seconds or more starts a new one.

    Returns a list of lists of the original (t, value) pairs. A gap exactly equal to idle_gap
    does start a new session. Empty input gives []. Raises ValueError if idle_gap <= 0 or
    timestamps decrease.
    """
    if idle_gap <= 0:
        raise ValueError("idle_gap must be positive")
    _check(points)
    sessions = []
    for i, point in enumerate(points):
        if i == 0 or point[0] - points[i - 1][0] >= idle_gap:
            sessions.append([])
        sessions[-1].append(point)
    return sessions


def rate_of_change(points, lag):
    """Return [(t, rate)] where rate is (v_i - v_j) / (t_i - t_j) per second.

    Point j is the latest point with t_j <= t_i - lag (equality allowed). If there is no such
    point the rate is None. Raises ValueError if lag <= 0 or timestamps decrease.
    """
    if lag <= 0:
        raise ValueError("lag must be positive")
    _check(points)
    times = [t for t, _ in points]
    out = []
    for t, v in points:
        j = bisect.bisect_right(times, t - lag) - 1
        if j < 0:
            out.append((t, None))
        else:
            out.append((t, (v - points[j][1]) / (t - times[j])))
    return out
