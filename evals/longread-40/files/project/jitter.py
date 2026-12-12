"""Backoff jitter strategies for spreading out retries.

Delays are integer milliseconds. Randomness never comes from the module itself: functions
that draw a random value take an `rng`, any object with a `randint(a, b)` method that
returns an integer from a to b inclusive (a `random.Random` instance qualifies), so results
are reproducible when the caller seeds it. The strategy names are 'none', 'full' and 'equal'.
"""
import random

KINDS = ("none", "full", "equal")


def full_jitter(delay_ms: int, rng) -> int:
    """Pick a delay uniformly from 0 to `delay_ms`, both ends possible.

    Calls `rng.randint(0, delay_ms)` exactly once and returns its result. Raises ValueError
    if `delay_ms` is negative.
    """
    if delay_ms < 0:
        raise ValueError("negative delay")
    return rng.randint(0, delay_ms)


def equal_jitter(delay_ms: int, rng) -> int:
    """Keep half of the delay and randomise the rest.

    With `half = delay_ms // 2` (rounded down), returns `half + rng.randint(0, delay_ms - half)`
    using one call to `rng.randint`. For an odd delay the fixed part is the smaller half, so
    7 gives a result between 3 and 7. Raises ValueError if `delay_ms` is negative.
    """
    if delay_ms < 0:
        raise ValueError("negative delay")
    half = delay_ms // 2
    return half + rng.randint(0, delay_ms - half)


def decorrelated_jitter(prev_ms: int, base_ms: int, cap_ms: int, rng) -> int:
    """Next delay that depends on the previous one, never above `cap_ms`.

    Draws `rng.randint(base_ms, hi)` once, where `hi = max(base_ms, prev_ms * 3)`, and
    returns the smaller of that draw and `cap_ms`. Raises ValueError if `base_ms` or
    `prev_ms` is negative or if `cap_ms < base_ms`.
    """
    if base_ms < 0 or prev_ms < 0 or cap_ms < base_ms:
        raise ValueError("invalid decorrelated jitter parameters")
    hi = max(base_ms, prev_ms * 3)
    return min(cap_ms, rng.randint(base_ms, hi))


def decorrelated_sequence(seed: int, base_ms: int, cap_ms: int, n: int) -> list:
    """List of `n` decorrelated delays produced by `random.Random(seed)`.

    The first call to `decorrelated_jitter` uses `prev_ms = base_ms`; every later call uses
    the value just produced. Returns [] for `n` of 0. Raises ValueError if `n` is negative
    or the parameters are invalid for `decorrelated_jitter`.
    """
    if n < 0:
        raise ValueError("negative count")
    rng = random.Random(seed)
    prev = base_ms
    out = []
    for _ in range(n):
        prev = decorrelated_jitter(prev, base_ms, cap_ms, rng)
        out.append(prev)
    return out


def jitter_bounds(kind: str, delay_ms: int) -> tuple:
    """Smallest and largest delay a strategy can return, as (low, high), both inclusive.

    'none' gives (delay_ms, delay_ms); 'full' gives (0, delay_ms); 'equal' gives
    (delay_ms // 2, delay_ms). Raises ValueError for an unknown `kind` or a negative delay.
    """
    if kind not in KINDS or delay_ms < 0:
        raise ValueError("invalid kind or delay")
    if kind == "none":
        return delay_ms, delay_ms
    if kind == "full":
        return 0, delay_ms
    return delay_ms // 2, delay_ms


def distinct_values(kind: str, delay_ms: int) -> int:
    """How many different integer delays a strategy can produce.

    Counts both bounds from `jitter_bounds`, so 'full' with a delay of 9 gives 10 and
    'none' always gives 1. Raises ValueError under the same conditions as `jitter_bounds`.
    """
    low, high = jitter_bounds(kind, delay_ms)
    return high - low + 1


def expected_delay(kind: str, delay_ms: int) -> float:
    """Mean delay of a strategy when every possible integer value is equally likely.

    'none' gives `delay_ms`; 'full' gives `delay_ms / 2`; 'equal' gives
    `delay_ms // 2 + (delay_ms - delay_ms // 2) / 2`, so 7 gives 5.0. Raises ValueError
    under the same conditions as `jitter_bounds`.
    """
    low, high = jitter_bounds(kind, delay_ms)
    return (low + high) / 2


def scaled_jitter(delay_ms: int, ratio: float, u: float) -> int:
    """Deterministic spread of +/- `ratio` around the delay, selected by `u` in [0, 1].

    Returns `round(delay_ms * (1 - ratio + 2 * ratio * u))`, where `round` sends exact halves
    to the even neighbour. So u = 0 gives the low end, u = 1 the high end and u = 0.5
    returns the delay itself. Raises ValueError if `delay_ms` is negative, `ratio` is outside
    [0, 1], or `u` is outside [0, 1].
    """
    if delay_ms < 0 or not 0 <= ratio <= 1 or not 0 <= u <= 1:
        raise ValueError("invalid scaled jitter arguments")
    return round(delay_ms * (1 - ratio + 2 * ratio * u))


def align_to_tick(delay_ms: int, tick_ms: int) -> int:
    """Round a delay up to the next multiple of the timer tick.

    A delay that is already a multiple is unchanged, and 0 stays 0. Raises ValueError if
    `delay_ms` is negative or `tick_ms` is not positive.
    """
    if delay_ms < 0 or tick_ms <= 0:
        raise ValueError("invalid delay or tick")
    return -(-delay_ms // tick_ms) * tick_ms


def jittered_schedule(delays_ms: list, kind: str, rng) -> list:
    """Apply one strategy to every delay in order, using the same `rng` throughout.

    'none' returns the delays unchanged without touching `rng`, 'full' uses `full_jitter`
    and 'equal' uses `equal_jitter`. Returns [] for an empty list. Raises ValueError for an
    unknown `kind` or a negative delay.
    """
    if kind not in KINDS:
        raise ValueError("unknown kind")
    if kind == "none":
        if any(d < 0 for d in delays_ms):
            raise ValueError("negative delay")
        return list(delays_ms)
    pick = full_jitter if kind == "full" else equal_jitter
    return [pick(d, rng) for d in delays_ms]
