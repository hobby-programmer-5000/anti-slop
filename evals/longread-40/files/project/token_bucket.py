"""Token-bucket arithmetic for rate limiting.

A bucket is described by plain numbers (current tokens, capacity, refill rate in tokens per
second) rather than by an object, so every function is a pure calculation. Time is always
expressed in seconds in this module, and token amounts may be fractional unless a function
says otherwise.
"""
import math


def refill(tokens: float, capacity: float, rate_per_s: float, elapsed_s: float) -> float:
    """Return the tokens after `elapsed_s` seconds of refilling at `rate_per_s` tokens per second.

    Elapsed is in seconds. The result is never above `capacity`, even if `tokens` already
    exceeded it. Raises ValueError if `rate_per_s` or `elapsed_s` is negative, or if
    `capacity` or `tokens` is negative.
    """
    if tokens < 0 or capacity < 0 or rate_per_s < 0 or elapsed_s < 0:
        raise ValueError("negative argument")
    return min(capacity, tokens + rate_per_s * elapsed_s)


def try_consume(tokens: float, cost: float) -> tuple:
    """Try to spend `cost` tokens; return (admitted, tokens_left).

    A request is admitted when `tokens >= cost` (an exactly sufficient balance is enough),
    and then `tokens_left` is `tokens - cost`. Otherwise it is rejected and the balance is
    returned unchanged. A cost of 0 is always admitted. Raises ValueError if `cost` is negative.
    """
    if cost < 0:
        raise ValueError("negative cost")
    if tokens >= cost:
        return True, tokens - cost
    return False, tokens


def time_until(tokens: float, cost: float, rate_per_s: float) -> float:
    """Seconds to wait until `cost` tokens are available at `rate_per_s` tokens per second.

    Returns 0.0 when `tokens >= cost` already. Otherwise returns `(cost - tokens) / rate_per_s`
    without rounding. Raises ValueError if `rate_per_s` is 0 or less while a wait is needed,
    or if `cost` is negative.
    """
    if cost < 0:
        raise ValueError("negative cost")
    if tokens >= cost:
        return 0.0
    if rate_per_s <= 0:
        raise ValueError("bucket never refills")
    return (cost - tokens) / rate_per_s


def time_to_full(tokens: float, capacity: float, rate_per_s: float) -> float:
    """Seconds until the bucket reaches `capacity` from `tokens`.

    Returns 0.0 if the bucket is already at or above capacity. Raises ValueError if
    `rate_per_s` is 0 or less while the bucket is not full.
    """
    gap = capacity - tokens
    if gap <= 0:
        return 0.0
    if rate_per_s <= 0:
        raise ValueError("bucket never refills")
    return gap / rate_per_s


def admission_offsets(tokens: float, capacity: float, rate_per_s: float, cost: float, count: int) -> list:
    """Offsets in seconds, from time 0, at which `count` requests of `cost` tokens are admitted.

    Requests are sent as soon as possible, one after another. Each offset is rounded to 6
    decimal places with the built-in `round`. A request that finds enough tokens is admitted
    at the same offset as the previous one. After waiting for a request the balance is
    exactly 0. The starting balance is limited to `capacity`. Returns [] when `count` is 0.
    Raises ValueError if `cost` exceeds `capacity`, `cost` is not positive, `count` is
    negative, or a wait is needed while `rate_per_s` is not positive.
    """
    if cost <= 0 or cost > capacity or count < 0:
        raise ValueError("invalid cost or count")
    level = min(tokens, capacity)
    now = 0.0
    out = []
    for _ in range(count):
        if level >= cost:
            level -= cost
        else:
            now += time_until(level, cost, rate_per_s)
            level = 0.0
        out.append(round(now, 6))
    return out


def max_admitted(capacity: float, rate_per_s: float, window_s: float) -> float:
    """Upper bound on the tokens spendable in a window that starts with a full bucket.

    Equal to `capacity + rate_per_s * window_s`: the full burst plus everything refilled
    during the window. Raises ValueError if any argument is negative.
    """
    if capacity < 0 or rate_per_s < 0 or window_s < 0:
        raise ValueError("negative argument")
    return capacity + rate_per_s * window_s


def tokens_for_bytes(n_bytes: int, bytes_per_token: int) -> int:
    """Number of whole tokens charged for a payload of `n_bytes`.

    Charged in blocks of `bytes_per_token` bytes, rounding up, so 1 byte costs 1 token and
    a payload of exactly one block costs 1 token. A payload of 0 bytes costs 0 tokens.
    Raises ValueError if `n_bytes` is negative or `bytes_per_token` is not positive.
    """
    if n_bytes < 0 or bytes_per_token <= 0:
        raise ValueError("invalid size")
    return -(-n_bytes // bytes_per_token)


def fill_percent(tokens: float, capacity: float) -> int:
    """Fill level as a whole percent, rounded half up (0.5 percent becomes 1).

    The level is clamped to the range 0..100. Raises ValueError if `capacity` is not positive.
    """
    if capacity <= 0:
        raise ValueError("capacity must be positive")
    pct = int(100 * tokens / capacity + 0.5)
    return max(0, min(100, pct))


def split_capacity(capacity: int, weights: list) -> list:
    """Divide an integer `capacity` among clients in proportion to `weights`.

    Uses the largest-remainder method: each client first gets the floor of its exact share,
    then the leftover tokens go one each to the clients with the largest fractional
    remainders. Ties between equal remainders go to the lower index. The shares always sum
    to `capacity`. Returns [] for empty `weights`. Raises ValueError if any weight is
    negative, if the weights sum to 0 while `weights` is not empty, or if `capacity` is negative.
    """
    if capacity < 0 or any(w < 0 for w in weights):
        raise ValueError("negative argument")
    if not weights:
        return []
    total = sum(weights)
    if total == 0:
        raise ValueError("weights sum to zero")
    base = [capacity * w // total for w in weights]
    rem = [capacity * w % total for w in weights]
    left = capacity - sum(base)
    order = sorted(range(len(weights)), key=lambda i: (-rem[i], i))
    for i in order[:left]:
        base[i] += 1
    return base


def whole_requests(tokens: float, cost: float) -> int:
    """How many requests of `cost` tokens the balance can pay for right now.

    Equal to `floor(tokens / cost)`; a balance of exactly `k * cost` pays for `k`. Raises
    ValueError if `cost` is not positive or `tokens` is negative.
    """
    if cost <= 0 or tokens < 0:
        raise ValueError("invalid argument")
    return math.floor(tokens / cost)
