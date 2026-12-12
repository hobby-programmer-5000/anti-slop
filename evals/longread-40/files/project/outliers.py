"""Rule-based outlier detection for one-dimensional numeric samples.

Three families of rules are offered: Tukey fences built from quartiles (the quartiles are
the medians of the lower and upper halves of the sorted data, the middle value being left
out of both halves when the count is odd), z-score rules based on the sample mean and
sample standard deviation (divisor n - 1), and the median-absolute-deviation rule
(modified z-score). Outlier tests are strict: a value exactly on a fence or threshold is
not an outlier. Functions that report positions use 0-based indices into the input.
Invalid input raises ValueError.
"""
import math


def _mid(ordered):
    n = len(ordered)
    h = n // 2
    return ordered[h] if n % 2 else (ordered[h - 1] + ordered[h]) / 2


def _mean_sd(data):
    n = len(data)
    mean = math.fsum(data) / n
    return mean, math.sqrt(math.fsum((x - mean) ** 2 for x in data) / (n - 1))


def iqr_fences(data, k=1.5):
    """Return the Tukey fences (low, high) = (Q1 - k * IQR, Q3 + k * IQR).

    Q1 is the median of the lowest n // 2 sorted values and Q3 the median of the highest
    n // 2 sorted values, so for odd n the middle value belongs to neither half. IQR is Q3
    minus Q1. Raises ValueError if there are fewer than 2 values or k < 0.
    """
    if len(data) < 2 or k < 0:
        raise ValueError("need at least 2 values and k >= 0")
    ordered = sorted(data)
    half = len(ordered) // 2
    q1 = _mid(ordered[:half])
    q3 = _mid(ordered[len(ordered) - half:])
    spread = q3 - q1
    return q1 - k * spread, q3 + k * spread


def iqr_outliers(data, k=1.5):
    """Return the values lying strictly below the low fence or strictly above the high fence.

    The values come back in their original order, duplicates included. Fences are those of
    iqr_fences, so the same ValueError conditions apply.
    """
    low, high = iqr_fences(data, k)
    return [x for x in data if x < low or x > high]


def tail_counts(data, k=1.5):
    """Return (below, above): how many values lie strictly under the low fence and strictly
    over the high fence of iqr_fences(data, k).

    Raises ValueError under the same conditions as iqr_fences.
    """
    low, high = iqr_fences(data, k)
    return (sum(1 for x in data if x < low), sum(1 for x in data if x > high))


def winsorize_to_fences(data, k=1.5):
    """Return data with values beyond the Tukey fences replaced by the nearest fence value.

    Values inside or exactly on a fence are unchanged and the order is preserved. Results
    for clipped positions are floats equal to the fence. Raises ValueError under the same
    conditions as iqr_fences.
    """
    low, high = iqr_fences(data, k)
    return [low if x < low else high if x > high else x for x in data]


def zscores(data):
    """Return (x - mean) / s for every value, where s uses the sample divisor n - 1.

    If all values are equal (s == 0) every z-score is 0.0. Raises ValueError for fewer than
    2 values.
    """
    if len(data) < 2:
        raise ValueError("need at least 2 values")
    mean, sd = _mean_sd(data)
    if sd == 0:
        return [0.0] * len(data)
    return [(x - mean) / sd for x in data]


def zscore_outliers(data, threshold=3.0):
    """Return the indices whose absolute z-score is strictly greater than threshold.

    Indices are 0-based and ascending. A z-score exactly equal to the threshold is kept.
    Raises ValueError if threshold < 0 or there are fewer than 2 values.
    """
    if threshold < 0:
        raise ValueError("threshold must not be negative")
    return [i for i, z in enumerate(zscores(data)) if abs(z) > threshold]


def modified_zscores(data):
    """Return the modified z-scores 0.6745 * (x - median) / MAD for every value.

    MAD is the median of |x - median| (the usual median, averaging the two middle values for
    an even count). If MAD is 0, values equal to the median score 0.0 and the others score
    +inf or -inf according to their side of the median. Raises ValueError for empty data.
    """
    if not data:
        raise ValueError("empty data")
    ordered = sorted(data)
    med = _mid(ordered)
    mad = _mid(sorted(abs(x - med) for x in data))
    if mad == 0:
        return [0.0 if x == med else math.copysign(math.inf, x - med) for x in data]
    return [0.6745 * (x - med) / mad for x in data]


def mad_outliers(data, threshold=3.5):
    """Return the 0-based indices whose absolute modified z-score is strictly above threshold.

    Raises ValueError if threshold < 0 or data is empty.
    """
    if threshold < 0:
        raise ValueError("threshold must not be negative")
    return [i for i, z in enumerate(modified_zscores(data)) if abs(z) > threshold]


def rolling_outlier_flags(data, window, threshold=3.0):
    """Return a list of booleans, True where a value deviates from the values just before it.

    For index i >= window, the reference is the previous `window` values (indices i - window
    to i - 1, the value itself excluded). The flag is True when |x_i - mean| is strictly
    greater than threshold * s, where mean and s (sample divisor n - 1) come from the
    reference. If s is 0 the flag is True exactly when x_i differs from the mean. The first
    `window` entries are always False. Raises ValueError if window < 2 or threshold < 0.
    """
    if window < 2 or threshold < 0:
        raise ValueError("need window >= 2 and threshold >= 0")
    flags = []
    for i, x in enumerate(data):
        if i < window:
            flags.append(False)
            continue
        ref = data[i - window:i]
        mean, sd = _mean_sd(ref)
        flags.append(abs(x - mean) > threshold * sd)
    return flags
