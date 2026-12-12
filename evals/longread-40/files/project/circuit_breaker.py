"""Decision rules for a circuit breaker around a flaky dependency.

The module holds the arithmetic and the state table, not the state itself: callers pass in
the recent call outcomes or timestamps and receive a verdict. An outcome is a boolean
(True for a successful call, False for a failed one). Timestamps and durations are integer
milliseconds. The three states are the strings 'closed', 'open' and 'half_open'.
"""

STATES = ("closed", "open", "half_open")


def failure_rate(outcomes: list) -> float:
    """Fraction of failed calls in `outcomes`, as a float between 0.0 and 1.0.

    Returns 0.0 for an empty list (no calls means no failures).
    """
    if not outcomes:
        return 0.0
    return sum(1 for ok in outcomes if not ok) / len(outcomes)


def should_trip(outcomes: list, min_calls: int, threshold: float) -> bool:
    """True if the breaker should move from closed to open.

    Requires at least `min_calls` outcomes (exactly `min_calls` is enough) and a failure
    rate that is greater than or equal to `threshold`. Raises ValueError if `min_calls < 1`
    or `threshold` is outside the range 0 < threshold <= 1.
    """
    if min_calls < 1 or not 0 < threshold <= 1:
        raise ValueError("invalid trip parameters")
    return len(outcomes) >= min_calls and failure_rate(outcomes) >= threshold


def recent_events(events: list, now_ms: int, window_ms: int) -> list:
    """Keep the `(timestamp_ms, ok)` events that fall inside the sliding window.

    An event is kept when its age `now_ms - timestamp_ms` is at least 0 and strictly less
    than `window_ms`, so an event exactly `window_ms` old has expired and an event stamped
    in the future is dropped. The original order is preserved. Raises ValueError if
    `window_ms` is not positive.
    """
    if window_ms <= 0:
        raise ValueError("window must be positive")
    return [e for e in events if 0 <= now_ms - e[0] < window_ms]


def trailing_failures(outcomes: list) -> int:
    """Number of failures at the end of `outcomes`, counted back from the newest call.

    The newest outcome is the last element. Counting stops at the first success seen when
    walking backwards. Returns 0 for an empty list or when the newest call succeeded.
    """
    n = 0
    for ok in reversed(outcomes):
        if ok:
            break
        n += 1
    return n


def cooldown_elapsed(opened_at_ms: int, now_ms: int, cooldown_ms: int) -> bool:
    """True once an open breaker has waited long enough to allow a probe.

    Inclusive: the cooldown is over when `now_ms - opened_at_ms >= cooldown_ms`. Raises
    ValueError if `cooldown_ms` is negative.
    """
    if cooldown_ms < 0:
        raise ValueError("negative cooldown")
    return now_ms - opened_at_ms >= cooldown_ms


def remaining_cooldown_ms(opened_at_ms: int, now_ms: int, cooldown_ms: int) -> int:
    """Milliseconds left before a probe is allowed, never below 0.

    Equal to `opened_at_ms + cooldown_ms - now_ms`, or 0 once `cooldown_elapsed` is True.
    Raises ValueError if `cooldown_ms` is negative.
    """
    if cooldown_ms < 0:
        raise ValueError("negative cooldown")
    return max(0, opened_at_ms + cooldown_ms - now_ms)


def transition(state: str, event: str) -> str:
    """Next state for a state and an event.

    Events are 'trip', 'cooldown_over', 'success' and 'failure'. closed + trip gives open;
    open + cooldown_over gives half_open; half_open + success gives closed; half_open +
    failure gives open. Any other valid pair leaves the state unchanged. Raises ValueError
    for an unknown state or an unknown event.
    """
    if state not in STATES:
        raise ValueError("unknown state")
    if event not in ("trip", "cooldown_over", "success", "failure"):
        raise ValueError("unknown event")
    table = {
        ("closed", "trip"): "open",
        ("open", "cooldown_over"): "half_open",
        ("half_open", "success"): "closed",
        ("half_open", "failure"): "open",
    }
    return table.get((state, event), state)


def cooldown_for_trip(trip_count: int, base_ms: int, cap_ms: int) -> int:
    """Cooldown after the `trip_count`-th consecutive trip (1-based), doubling each time.

    The first trip waits `base_ms`, the second `2 * base_ms`, the third `4 * base_ms`, and
    so on, never more than `cap_ms`. Raises ValueError if `trip_count < 1` or if `base_ms`
    or `cap_ms` is negative.
    """
    if trip_count < 1 or base_ms < 0 or cap_ms < 0:
        raise ValueError("invalid cooldown parameters")
    return min(cap_ms, base_ms << (trip_count - 1))


def slow_call_ratio(durations_ms: list, slow_ms: int) -> float:
    """Fraction of calls that were slow, where slow means strictly longer than `slow_ms`.

    A call lasting exactly `slow_ms` is not slow. Returns 0.0 for an empty list.
    """
    if not durations_ms:
        return 0.0
    return sum(1 for d in durations_ms if d >= slow_ms) / len(durations_ms)


def probe_verdict(probe_results: list, required_successes: int) -> str:
    """Judge a half-open breaker from its probe results, oldest first.

    Walk the results in order. A failure seen before enough successes gives 'open'. Reaching
    `required_successes` successes gives 'closed' at that moment, and results after that
    point are ignored (a later failure does not matter). If the list ends before either
    happens the verdict is 'half_open'. Raises ValueError if
    `required_successes < 1`.
    """
    if required_successes < 1:
        raise ValueError("required_successes must be at least 1")
    wins = 0
    for ok in probe_results:
        if not ok:
            return "open"
        wins += 1
        if wins == required_successes:
            return "closed"
    return "half_open"
