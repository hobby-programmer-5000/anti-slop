"""Bin edges and bin counts for building histograms.

A set of n bins is described by n + 1 ascending edges. Bin i covers [edges[i], edges[i+1])
(lower edge included, upper edge excluded) except for the last bin, which also includes its
upper edge. The module builds edges (equal width or logarithmic), picks bin counts from
common rules of thumb, assigns values to bins, and post-processes counts (cumulative sums,
densities, merging sparse bins). Invalid input raises ValueError.
"""
import bisect
import math


def equal_width_edges(lo, hi, bins):
    """Return bins + 1 equally spaced edges from lo to hi.

    Edge i is lo + i * (hi - lo) / bins, except that the final edge is exactly hi (never a
    float-accumulated value). Raises ValueError if bins < 1 or if lo >= hi.
    """
    if bins < 1 or lo >= hi:
        raise ValueError("need bins >= 1 and lo < hi")
    width = (hi - lo) / bins
    edges = [lo + i * width for i in range(bins)]
    edges.append(hi)
    return edges


def log_edges(lo, hi, bins):
    """Return bins + 1 geometrically spaced edges from lo to hi.

    Edge i is lo * (hi / lo) ** (i / bins); the first edge is exactly lo and the last is
    exactly hi. Raises ValueError if bins < 1, lo <= 0, or lo >= hi.
    """
    if bins < 1 or lo <= 0 or lo >= hi:
        raise ValueError("need bins >= 1 and 0 < lo < hi")
    ratio = hi / lo
    edges = [lo * ratio ** (i / bins) for i in range(1, bins)]
    return [lo] + edges + [hi]


def sturges_bins(n):
    """Return Sturges' rule bin count, ceil(log2(n)) + 1, for n observations.

    Computed exactly with integers, so n = 8 gives 4 and n = 9 gives 5; n = 1 gives 1.
    Raises ValueError if n < 1.
    """
    if n < 1:
        raise ValueError("n must be at least 1")
    return (n - 1).bit_length() + 1


def scott_width(data):
    """Return Scott's bin width, 3.49 * s * n ** (-1/3).

    s is the sample standard deviation (divisor n - 1) and n = len(data). The result is 0.0
    when all values are equal. Raises ValueError if there are fewer than 2 values.
    """
    n = len(data)
    if n < 2:
        raise ValueError("need at least 2 values")
    mean = math.fsum(data) / n
    var = math.fsum((x - mean) ** 2 for x in data) / (n - 1)
    return 3.49 * math.sqrt(var) * n ** (-1 / 3)


def bins_from_width(lo, hi, width):
    """Return how many bins of the given width are needed to cover lo..hi.

    The count is ceil((hi - lo) / width), but never less than 1, so lo == hi gives 1 bin.
    A range that is an exact multiple of width gets no extra bin. Raises ValueError if
    width <= 0 or lo > hi.
    """
    if width <= 0 or lo > hi:
        raise ValueError("need width > 0 and lo <= hi")
    return max(1, math.ceil((hi - lo) / width))


def _check(edges):
    if len(edges) < 2 or any(a >= b for a, b in zip(edges, edges[1:])):
        raise ValueError("edges must be at least 2 strictly ascending values")


def _locate(value, edges):
    _check(edges)
    if value < edges[0] or value > edges[-1]:
        return None
    return min(bisect.bisect_right(edges, value) - 1, len(edges) - 2)


def bin_index(value, edges):
    """Return the 0-based bin index of value, or None if it lies outside the edges.

    A value equal to an inner edge belongs to the bin starting at that edge; a value equal
    to the final edge belongs to the last bin. Raises ValueError unless edges holds at
    least 2 strictly ascending numbers.
    """
    return _locate(value, edges)


def count_into_bins(data, edges):
    """Return a list with one count per bin (len(edges) - 1 items).

    Uses the bin_index rules; values outside the edges are not counted anywhere. Empty data
    gives all zeros. Raises ValueError for invalid edges.
    """
    _check(edges)
    counts = [0] * (len(edges) - 1)
    for x in data:
        i = _locate(x, edges)
        if i is not None:
            counts[i] += 1
    return counts


def cumulative_counts(counts):
    """Return the running totals of counts; the result has the same length as the input.

    An empty list gives an empty list.
    """
    total = 0
    out = []
    for c in counts:
        total += c
        out.append(total)
    return out


def density(counts, edges):
    """Return per-bin density: count / (total * bin width), as floats.

    The densities integrate to 1 over the edges. When the total count is 0, every density is
    0.0. Raises ValueError unless len(edges) == len(counts) + 1 and the edges are strictly
    ascending.
    """
    if len(edges) != len(counts) + 1 or not counts:
        raise ValueError("edges must have one more item than counts")
    if any(a >= b for a, b in zip(edges, edges[1:])):
        raise ValueError("edges must be strictly ascending")
    total = sum(counts)
    if total == 0:
        return [0.0] * len(counts)
    return [c / (total * (b - a)) for c, a, b in zip(counts, edges, edges[1:])]


def mode_bin(counts):
    """Return the index of the bin with the highest count; ties go to the lowest index.

    Raises ValueError for an empty list.
    """
    if not counts:
        raise ValueError("no bins")
    return len(counts) - 1 - counts[::-1].index(max(counts))


def merge_small_bins(counts, edges, min_count):
    """Merge neighbouring bins so that every bin holds at least min_count items.

    Bins are scanned left to right, accumulating counts; as soon as the accumulated count
    reaches min_count (>=), the group is closed. Leftover bins at the right end whose total
    is still below min_count are added to the last closed group, or form the single group
    if none was closed. Returns (new_edges, new_counts). Raises ValueError if min_count is
    negative, counts is empty, or len(edges) != len(counts) + 1.
    """
    if min_count < 0 or not counts or len(edges) != len(counts) + 1:
        raise ValueError("invalid arguments")
    new_edges = [edges[0]]
    new_counts = []
    acc = 0
    open_group = False
    for i, c in enumerate(counts):
        acc += c
        open_group = True
        if acc >= min_count:
            new_counts.append(acc)
            new_edges.append(edges[i + 1])
            acc = 0
            open_group = False
    if open_group:
        if new_counts:
            new_counts[-1] += acc
            new_edges[-1] = edges[-1]
        else:
            new_counts.append(acc)
            new_edges.append(edges[-1])
    return new_edges, new_counts
