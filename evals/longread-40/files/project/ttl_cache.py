"""Time-to-live bookkeeping for a plain dict used as a cache store.

The store is an ordinary dict supplied by the caller that maps each key to a pair
`(value, expires_at_ms)`; the dict is the only state and it is the only thing these functions
modify. All times are integer milliseconds on a clock the caller controls. An entry is live
while `now_ms < expires_at_ms`, so an entry whose expiry equals the current time is already
expired.
"""


def put(store: dict, key, value, now_ms: int, ttl_ms: int) -> int:
    """Store `value` under `key`, replacing any existing entry, and return its expiry time.

    The expiry is `now_ms + ttl_ms`. Raises ValueError if `ttl_ms` is not positive; the store
    is left untouched in that case.
    """
    if ttl_ms <= 0:
        raise ValueError("ttl must be positive")
    expires = now_ms + ttl_ms
    store[key] = (value, expires)
    return expires


def get(store: dict, key, now_ms: int, default=None):
    """Return the live value for `key`, or `default`.

    A missing key returns `default`. An expired entry (`now_ms >= expires_at_ms`) is deleted
    from the store and `default` is returned. A live entry is returned unchanged.
    """
    entry = store.get(key)
    if entry is None:
        return default
    if now_ms < entry[1]:
        return entry[0]
    del store[key]
    return default


def purge_expired(store: dict, now_ms: int) -> int:
    """Delete every entry with `expires_at_ms <= now_ms` and return how many were deleted."""
    dead = [k for k, (_, exp) in store.items() if exp <= now_ms]
    for k in dead:
        del store[k]
    return len(dead)


def remaining_ttl_ms(store: dict, key, now_ms: int) -> int:
    """Milliseconds until `key` expires, or 0 if it is missing or already expired.

    Does not modify the store. An entry that expires exactly at `now_ms` reports 0.
    """
    entry = store.get(key)
    if entry is None:
        return 0
    return max(0, entry[1] - now_ms)


def touch(store: dict, key, now_ms: int, ttl_ms: int) -> bool:
    """Restart the clock on a live entry; return True if it was extended.

    The new expiry is `now_ms + ttl_ms`, replacing the old one even if it is earlier. Returns
    False and changes nothing when the key is missing or expired (an expired entry is not
    deleted here). Raises ValueError if `ttl_ms` is not positive.
    """
    if ttl_ms <= 0:
        raise ValueError("ttl must be positive")
    entry = store.get(key)
    if entry is None or now_ms >= entry[1]:
        return False
    store[key] = (entry[0], now_ms + ttl_ms)
    return True


def evict_soonest(store: dict, max_size: int) -> list:
    """Shrink the store to at most `max_size` entries by removing those expiring soonest.

    Entries are removed one at a time in order of smallest `expires_at_ms`; when several
    entries share an expiry, the one inserted earliest goes first. Returns the evicted keys
    in eviction order, or [] if nothing had to go. `max_size` of 0 empties the store. Raises
    ValueError if `max_size` is negative.
    """
    if max_size < 0:
        raise ValueError("negative max_size")
    evicted = []
    for _ in range(len(store) - max_size):
        victim = min(store, key=lambda k: store[k][1])
        del store[victim]
        evicted.append(victim)
    return evicted


def next_expiry_ms(store: dict):
    """Smallest `expires_at_ms` in the store, or None when the store is empty.

    Expired entries that have not been purged are included.
    """
    if not store:
        return None
    return min(exp for _, exp in store.values())


def ttl_histogram(store: dict, now_ms: int, bucket_ms: int) -> list:
    """Count live entries by how much life they have left, in buckets of `bucket_ms`.

    An entry with `r` ms remaining falls in bucket `r // bucket_ms`, so bucket 0 holds 1 to
    `bucket_ms - 1` ms remaining. Expired entries are ignored. The list runs from bucket 0 to
    the highest occupied bucket, with 0 for empty buckets in between, and is [] when no entry
    is live. Raises ValueError if `bucket_ms` is not positive.
    """
    if bucket_ms <= 0:
        raise ValueError("bucket must be positive")
    counts = {}
    for _, exp in store.values():
        left = exp - now_ms
        if left > 0:
            counts[left // bucket_ms] = counts.get(left // bucket_ms, 0) + 1
    if not counts:
        return []
    return [counts.get(i, 0) for i in range(max(counts) + 1)]


def shorten_ttl(ttl_ms: int, margin_pct: int) -> int:
    """Reduce a TTL by `margin_pct` percent, rounding the result down to a whole ms.

    Computed as `ttl_ms * (100 - margin_pct) // 100` in integers, so 999 ms with a 10 percent
    margin gives 899. Raises ValueError if `ttl_ms` is negative or `margin_pct` is outside 0..100.
    """
    if ttl_ms < 0 or not 0 <= margin_pct <= 100:
        raise ValueError("invalid ttl or margin")
    return ttl_ms * (100 - margin_pct) // 100


def freshness(store: dict, key, now_ms: int, stale_ms: int) -> str:
    """Classify an entry for stale-while-revalidate serving.

    Returns 'fresh' while `now_ms < expires_at_ms`, 'stale' while
    `expires_at_ms <= now_ms < expires_at_ms + stale_ms`, and 'miss' for a missing key or any
    later time. A `stale_ms` of 0 means there is no stale period. Does not modify the store.
    Raises ValueError if `stale_ms` is negative.
    """
    if stale_ms < 0:
        raise ValueError("negative stale period")
    entry = store.get(key)
    if entry is None:
        return "miss"
    if now_ms < entry[1]:
        return "fresh"
    if now_ms < entry[1] + stale_ms:
        return "stale"
    return "miss"
