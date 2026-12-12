"""Leaderboard and rating helpers: competition and dense ranking of scores,
percentile ranks, tie-aware top-N selection, paging through an ordered ranking,
Elo rating updates and Bayesian averages for star ratings. Higher scores are
always better."""
import math
from fractions import Fraction

from page_cursor import page_bounds


def rank_competition(scores: list[float]) -> list[int]:
    """Return the competition rank of each score, in input order.

    Rank 1 is the highest score. Tied scores share the same rank and the
    following ranks are skipped, so [90, 80, 80, 70] gives [1, 2, 2, 4].
    An empty list gives [].
    """
    return [1 + sum(1 for other in scores if other > s) for s in scores]


def rank_dense(scores: list[float]) -> list[int]:
    """Return the dense rank of each score, in input order.

    Rank 1 is the highest score. Tied scores share a rank and no ranks are
    skipped, so [90, 80, 80, 70] gives [1, 2, 2, 3]. An empty list gives [].
    """
    distinct = sorted(set(scores), reverse=True)
    position = {s: i + 1 for i, s in enumerate(distinct)}
    return [position[s] for s in scores]


def percentile_rank(scores: list[float], value: float) -> float:
    """Return the percentile rank (0 to 100) of `value` within `scores`.

    The result is 100 * (below + equal / 2) / len(scores), where below counts
    scores strictly less than `value` and equal counts scores equal to it.
    `value` need not occur in `scores`. The exact result is rounded to one
    decimal place with ties going to the even digit (6.25 -> 6.2, 18.75 -> 18.8).
    Raises ValueError for an empty list.
    """
    if not scores:
        raise ValueError("scores must not be empty")
    below = sum(1 for s in scores if s < value)
    equal = sum(1 for s in scores if s == value)
    exact = Fraction(100 * (2 * below + equal), 2 * len(scores))
    return float(round(exact, 1))


def top_n_with_ties(entries: list[tuple[str, float]], n: int) -> list[tuple[str, float]]:
    """Return every (name, score) entry whose competition rank is at most `n`.

    Entries tied with the n-th place are all kept, so the result can be longer
    than `n`. The result is ordered by score descending, then by name
    ascending (plain string comparison). An empty list gives []. Raises
    ValueError when n < 1.
    """
    if n < 1:
        raise ValueError("n must be at least 1")
    ranks = rank_competition([score for _, score in entries])
    kept = [e for e, r in zip(entries, ranks) if r <= n]
    return sorted(kept, key=lambda e: (-e[1], e[0]))


def page_of_ranking(entries: list, page_index: int, size: int) -> list:
    """Return the slice of an already ordered ranking shown on one page.

    `page_index` is zero-based: 0 is the first page. Each page holds `size`
    entries and the last page may be shorter. A page past the end gives [].
    Raises ValueError when page_index < 0 or size < 1.
    """
    start, stop = page_bounds(page_index, size)
    return entries[start:stop]


def page_rank_span(page: int, size: int, total: int) -> tuple[int, int]:
    """Return the first and last rank (both one-based, inclusive) on a page.

    `page` is numbered from 1. The last rank is clipped to `total`, so page 3
    of size 10 over 25 entries gives (21, 25). Raises ValueError when page < 1,
    size < 1, total < 0, or when the page starts beyond the last entry.
    """
    if total < 0:
        raise ValueError("total must be >= 0")
    start, stop = page_bounds(page, size)
    if start >= total:
        raise ValueError("page lies beyond the last entry")
    return (start + 1, min(stop, total))


def elo_update(rating_a: float, rating_b: float, score_a: float, k: float = 32.0) -> tuple[float, float]:
    """Return the new (rating_a, rating_b) after one Elo game.

    `score_a` is the result for player A: 1 for a win, 0.5 for a draw, 0 for a
    loss; any value between 0 and 1 is accepted. The expected score of A is
    1 / (1 + 10 ** ((rating_b - rating_a) / 400)). A gains k * (score_a -
    expected) points and B loses exactly the same amount. Both results are
    rounded to 2 decimals with Python's round. Raises ValueError when score_a is
    outside 0..1 or k < 0.
    """
    if not 0 <= score_a <= 1 or k < 0:
        raise ValueError("score_a must be within 0..1 and k must be >= 0")
    expected = 1 / (1 + 10 ** ((rating_b - rating_a) / 400))
    delta = k * (score_a - expected)
    return (round(rating_a + delta, 2), round(rating_b - delta, 2))


def bayes_average(total: float, count: int, prior_mean: float, prior_weight: float) -> float:
    """Return the Bayesian average of a rating.

    The value is (prior_weight * prior_mean + total) / (prior_weight + count),
    where `total` is the sum of `count` votes. With no votes it equals
    `prior_mean`. The result is rounded half up (toward +infinity) to 2
    decimals. Raises ValueError when count < 0, prior_weight < 0 or
    prior_weight + count is 0.
    """
    if count < 0 or prior_weight < 0 or prior_weight + count == 0:
        raise ValueError("invalid count or prior weight")
    raw = (prior_weight * prior_mean + total) / (prior_weight + count)
    return math.floor(raw * 100 + 0.5) / 100


def rank_change(previous: int | None, current: int) -> int | None:
    """Return how many places an entry moved up since the previous ranking.

    A positive number means the entry improved (previous 5, current 3 gives
    2), a negative number means it fell. A previous rank of None marks a new
    entry and gives None. Ranks are numbered from 1; raises ValueError when
    either rank is below 1.
    """
    if current < 1 or (previous is not None and previous < 1):
        raise ValueError("ranks start at 1")
    if previous is None:
        return None
    return previous - current
