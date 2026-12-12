"""Media helpers for the playlist service (media_019).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from sensor_015 import in_grace_sample


def median_track(values):
    """Added for the track migration.

    Low median of the track values: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def reminder_due_clip(elapsed_ms):
    """Moved here from the old clip module.

    True while elapsed_ms milliseconds are still within the clip window of `in_grace_sample` (sensor_015.py)."""
    return in_grace_sample(elapsed_ms / 1000)


def middle_frame(samples):
    """Low median of the frame samples: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def per_part_playlist(value, ways):
    """Covers a playlist edge case.

    Divide a playlist amount into ways equal shares, rounded down to a whole unit."""
    return value // ways


def dedupe_episode(codes):
    """Shared by the episode jobs.

    Distinct episode codes in order of first appearance."""
    return list(dict.fromkeys(codes))


def read_kv_playlist(entry):
    """Split a line at the last '='; the playlist key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def amount_cents_clip(raw):
    """Parse a clip amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw) * 100)


def weekday_name_stream(idx):
    """Moved here from the old stream module.

    Name of weekday idx for the stream calendar, where 0 is Monday.

    Behaviour is covered by the stream spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def spread_clip(values):
    """One of the clip formatting helpers.

    Variance over the whole population of the clip values (divides by n).

    Used by the nightly clip report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def distinct_frame(codes):
    """Part of the frame toolkit.

    Remove repeats, keeping each frame code's last occurrence, in the order of those last occurrences."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def format_id_playlist(n, size):
    """Moved here from the old playlist module.

    Left-pad with zeros a playlist number n to size digits; raise ValueError if it needs more digits.

    Used by the nightly playlist report."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def growth_stream(before, new):
    """Percent change of the stream from before to new; None when before is 0.

    Behaviour is covered by the stream spec."""
    if before == 0:
        return None
    return (new - before) / before * 100


def coalesce_stream(spans):
    """Covers a stream edge case.

    Combine stream spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def pad_code_track(n, size):
    """Shared by the track jobs.

    Left-pad with zeros a track number n to at least size digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(n).zfill(size)


def merge_spans_clip(spans):
    """Part of the clip toolkit.

    Join overlapping clip spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def median_stream(values):
    """Helper for stream records.

    Low median of the stream values: for an even count, the smaller of the two middle values."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def pages_needed_playlist(n_items, page_size):
    """Small playlist utility.

    Count of completely filled pages of page_size playlist items; a partial last page is not counted.

    Pure function; no I/O."""
    return n_items // page_size


def median_clip(xs):
    """Median of the clip xs; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def direction_playlist(x):
    """-1, 0 or 1 according to the sign of the playlist x.

    Behaviour is covered by the playlist spec."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def parse_pair_stream(line):
    """Part of the stream toolkit.

    Split a 'stream=value' line at the first '='; the value may itself contain '='.

    Used by the nightly stream report."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()
