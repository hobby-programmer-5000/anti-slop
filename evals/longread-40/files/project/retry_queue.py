"""Scheduling rules for a retry queue with exponential backoff and a retry budget.

Delays and timestamps are integer milliseconds unless a name says otherwise. Attempt numbers
are 1-based: attempt 1 is the original try, attempt 2 is the first retry. The retry budget is
a token bucket whose arithmetic comes from the token_bucket module, which works in seconds.
"""
from decimal import Decimal, InvalidOperation

from token_bucket import refill


def backoff_delay_ms(attempt: int, base_ms: int, factor: float, cap_ms: int) -> int:
    """Delay in ms to wait after failed attempt number `attempt` (1-based).

    The raw delay is `base_ms * factor ** (attempt - 1)`; it is limited to `cap_ms` first
    and then rounded to a whole ms with the built-in `round` (halves go to the even
    neighbour). Raises ValueError if `attempt < 1`, `base_ms < 0`, `cap_ms < 0`, or `factor < 1`.
    """
    if attempt < 1 or base_ms < 0 or cap_ms < 0 or factor < 1:
        raise ValueError("invalid backoff parameters")
    return round(min(cap_ms, base_ms * factor ** (attempt - 1)))


def total_wait_ms(max_attempts: int, base_ms: int, factor: float, cap_ms: int) -> int:
    """Sum of all waits a job can incur if it fails every attempt.

    A job with `max_attempts` attempts waits after attempts 1 .. max_attempts - 1 only; no
    wait follows the last attempt. Each wait is `backoff_delay_ms`. Returns 0 for
    `max_attempts` of 1. Raises ValueError if `max_attempts < 1`.
    """
    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1")
    return sum(backoff_delay_ms(n, base_ms, factor, cap_ms) for n in range(1, max_attempts))


def should_retry(attempts_made: int, max_attempts: int) -> bool:
    """True if another attempt is allowed after `attempts_made` attempts have been made.

    `max_attempts` counts the original try, so with `max_attempts` 3 a job that has made 2
    attempts may retry and one that has made 3 may not. Raises ValueError if
    `attempts_made < 1` or `max_attempts < 1`.
    """
    if attempts_made < 1 or max_attempts < 1:
        raise ValueError("counts must be at least 1")
    return attempts_made < max_attempts


def classify_status(code: int) -> str:
    """Map an HTTP status code to 'ok', 'retry' or 'fail'.

    200 through 299 inclusive are 'ok'. The codes 408, 425, 429, 500, 502, 503 and 504 are
    'retry'. Every other code, including 501 and 505, is 'fail'.
    """
    if 200 <= code <= 299:
        return "ok"
    if code in (408, 425, 429, 500, 502, 503, 504):
        return "retry"
    return "fail"


def parse_retry_after_ms(value: str) -> int:
    """Convert a Retry-After header holding decimal seconds into whole milliseconds.

    Surrounding whitespace is ignored. The seconds value is multiplied by 1000 exactly
    (decimal arithmetic) and rounded to the nearest ms, with halves going to the even
    neighbour, so "0.0005" gives 0 and "0.0015" gives 2. Raises ValueError for a negative
    value, a non-number, or NaN or infinity.
    """
    try:
        seconds = Decimal(value.strip())
    except InvalidOperation:
        raise ValueError("not a number") from None
    if not seconds.is_finite() or seconds < 0:
        raise ValueError("not a non-negative finite number")
    return round(seconds * 1000)


def due_jobs(jobs: list, now_ms: int, base_ms: int, factor: float, cap_ms: int) -> list:
    """Ids of the jobs that may run at `now_ms`, in the order they became ready.

    Each job is a tuple `(job_id, failed_at_ms, attempt)` where `attempt` is the number of
    the attempt that failed. A job is ready at `failed_at_ms + backoff_delay_ms(attempt, ...)`
    and is due when that time is at or before `now_ms` (inclusive). The result is sorted by
    ready time, with equal ready times ordered by `job_id` ascending.
    """
    ready = []
    for job_id, failed_at_ms, attempt in jobs:
        at = failed_at_ms + backoff_delay_ms(attempt, base_ms, factor, cap_ms)
        if at <= now_ms:
            ready.append((at, job_id))
    ready.sort()
    return [job_id for _, job_id in ready]


def split_dead_letters(jobs: list, max_attempts: int) -> tuple:
    """Split `(job_id, attempts_made)` pairs into (retryable, dead) lists.

    A job is dead when `should_retry` is False for it, that is when `attempts_made >=
    max_attempts`. Both lists keep the input order.
    """
    live, dead = [], []
    for job in jobs:
        (live if should_retry(job[1], max_attempts) else dead).append(job)
    return live, dead


def budget_after_ms(tokens: float, capacity: float, rate_per_s: float, elapsed_ms: int) -> float:
    """Retry-budget tokens left after `elapsed_ms` milliseconds of refilling.

    `elapsed_ms` is in milliseconds; the bucket refills at `rate_per_s` tokens per second. The result never exceeds `capacity`. Raises
    ValueError if `elapsed_ms` is negative.
    """
    return refill(tokens, capacity, rate_per_s, elapsed_ms)


def budget_decisions(capacity: float, rate_per_s: float, gaps_ms: list) -> list:
    """For a stream of failures, say which ones get a retry from the budget.

    The budget starts full at `capacity` tokens. For each gap in `gaps_ms` (milliseconds
    since the previous failure; the first gap is measured from the start) the budget is
    refilled first, then one token is spent if at least 1.0 is available (exactly 1.0
    counts). The result has one boolean per gap, True where a token was spent.
    """
    level = capacity
    out = []
    for gap in gaps_ms:
        level = refill(level, capacity, rate_per_s, gap / 1000)
        if level >= 1.0:
            level -= 1.0
            out.append(True)
        else:
            out.append(False)
    return out


def next_wake_ms(jobs: list, base_ms: int, factor: float, cap_ms: int):
    """Earliest time in ms at which any job becomes ready, or None for an empty list.

    Jobs use the same `(job_id, failed_at_ms, attempt)` shape as `due_jobs`; a job's ready
    time is `failed_at_ms + backoff_delay_ms(attempt, ...)`.
    """
    times = [f + backoff_delay_ms(a, base_ms, factor, cap_ms) for _, f, a in jobs]
    return min(times) if times else None
