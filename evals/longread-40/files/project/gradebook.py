"""Gradebook arithmetic for a course with weighted categories.

Scores are percentages on a 0-100 scale unless a function says otherwise. The module covers
weighted averages, dropping the lowest scores of a category, letter grades and 4.0-scale grade
points, credit-weighted GPA, the score needed on remaining work to reach a target, late
penalties charged per started day, and competition ranking. All functions are
pure and deterministic; invalid input raises ValueError.
"""
import math


def weighted_average(scores, weights):
    """Return sum(score * weight) / sum(weights) as a float.

    scores and weights must be equal-length, non-empty sequences. Weights must be >= 0 and
    must not all be zero (a zero weight is allowed for individual items). Raises ValueError
    for empty input, mismatched lengths, a negative weight, or a total weight of zero.
    """
    if len(scores) != len(weights) or not scores:
        raise ValueError("scores and weights must be non-empty and equal length")
    if any(w < 0 for w in weights):
        raise ValueError("negative weight")
    total = sum(weights)
    if total == 0:
        raise ValueError("total weight is zero")
    return sum(s * w for s, w in zip(scores, weights)) / total


def drop_lowest(scores, n=1):
    """Return a new list with the n lowest scores removed, keeping the original order.

    When the lowest value occurs several times, the earliest occurrences (lowest index) are
    the ones removed. n == 0 returns a copy; n == len(scores) returns an empty list. Raises
    ValueError if n is negative or larger than len(scores).
    """
    if n < 0 or n > len(scores):
        raise ValueError("n out of range")
    order = sorted(range(len(scores)), key=lambda i: (scores[i], i))
    gone = set(order[:n])
    return [s for i, s in enumerate(scores) if i not in gone]


def letter_grade(percent):
    """Map a percentage to a letter: A, B, C, D or F.

    The percentage is first rounded half up to a whole number (89.5 becomes 90, 89.49 stays
    89). Then 90 and above is A, 80-89 is B, 70-79 is C, 60-69 is D and anything lower is F.
    Raises ValueError if percent is outside 0..100 (both ends allowed, checked before
    rounding) or is NaN.
    """
    if not 0 <= percent <= 100:
        raise ValueError("percent must be within 0..100")
    whole = int(percent + 0.5)
    for cutoff, letter in ((90, "A"), (80, "B"), (70, "C"), (60, "D")):
        if whole >= cutoff:
            return letter
    return "F"


def grade_points(letter):
    """Return 4.0-scale points for a letter grade with an optional '+' or '-' suffix.

    Base points are A=4.0, B=3.0, C=2.0, D=1.0, F=0.0. A '+' adds 0.3 and a '-' subtracts
    0.3, except that A+ is capped at 4.0 and F+ / F- do not exist. Input is case-insensitive
    and surrounding whitespace is ignored. The result is rounded to one decimal. Raises
    ValueError for anything else.
    """
    text = letter.strip().upper()
    base = {"A": 4.0, "B": 3.0, "C": 2.0, "D": 1.0, "F": 0.0}
    if not text or text[0] not in base or len(text) > 2:
        raise ValueError("unknown grade")
    points = base[text[0]]
    if len(text) == 2:
        if text[1] not in "+-" or text[0] == "F":
            raise ValueError("unknown grade")
        points += 0.3 if text[1] == "+" else -0.3
    return round(min(points, 4.0), 1)


def gpa(courses):
    """Return the credit-weighted grade point average rounded to 2 decimals.

    courses is a non-empty list of (letter, credits) pairs; letters follow grade_points and
    credits must be > 0. The average is sum(points * credits) / sum(credits) passed through
    the built-in round(value, 2), so a binary-exact tie goes to the even last digit.
    Raises ValueError for an empty list or non-positive credits.
    """
    if not courses:
        raise ValueError("no courses")
    total = 0.0
    credits = 0.0
    for letter, cr in courses:
        if cr <= 0:
            raise ValueError("credits must be positive")
        total += grade_points(letter) * cr
        credits += cr
    return round(total / credits, 2)


def category_percent(categories):
    """Return the overall percentage from weighted categories.

    categories maps a name to (scores, weight, drop) where drop is how many lowest scores
    to discard first (see drop_lowest). Each category's value is the plain mean of its
    remaining scores. A category with no scores left (no work yet, or everything dropped)
    is left out and the remaining weights are renormalised. Raises ValueError if every
    category is left out, if a drop count is invalid, or if a weight is invalid.
    """
    means = []
    weights = []
    for scores, weight, drop in categories.values():
        kept = drop_lowest(list(scores), drop)
        if not kept:
            continue
        means.append(sum(kept) / len(kept))
        weights.append(weight)
    if not means:
        raise ValueError("no category has scores")
    return weighted_average(means, weights)


def points_needed(current_percent, current_weight, target_percent, remaining_weight):
    """Return the average percentage required on the remaining work to hit the target.

    Weights are in the same arbitrary unit (for example percent of the course). Solves
    (current_percent * current_weight + x * remaining_weight) / (current_weight +
    remaining_weight) == target_percent for x and returns it as a float. The result is not
    clamped: above 100 means the target is out of reach and below 0 means it is already
    secured. Raises ValueError if remaining_weight <= 0 or current_weight < 0.
    """
    if remaining_weight <= 0 or current_weight < 0:
        raise ValueError("invalid weights")
    whole = current_weight + remaining_weight
    return (target_percent * whole - current_percent * current_weight) / remaining_weight


def late_penalty(score, hours_late, per_day=10.0):
    """Return score minus a penalty of per_day points for every started 24 hours late.

    hours_late <= 0 means on time and the score is returned unchanged (as a float). Any
    positive lateness counts the days rounded up: 1 hour and 24 hours are one day, 25 hours
    is two. The result never drops below 0.0. Raises ValueError if per_day is negative.
    """
    if per_day < 0:
        raise ValueError("per_day must not be negative")
    if hours_late <= 0:
        return float(score)
    days = -(-hours_late // 24)
    return max(0.0, score - days * per_day)


def rank_scores(scores):
    """Rank students by score, highest first, using competition ranking (1, 2, 2, 4).

    scores maps a name to a number. Returns a list of (name, rank) pairs ordered by score
    descending and then name ascending. Tied scores share the rank of the first of them and
    the next rank skips accordingly. An empty mapping gives an empty list.
    """
    ordered = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    ranked = []
    for i, (name, score) in enumerate(ordered):
        if i > 0 and score == ordered[i - 1][1]:
            rank = ranked[-1][1]
        else:
            rank = i + 1
        ranked.append((name, rank))
    return ranked

