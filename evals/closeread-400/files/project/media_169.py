"""Media helpers for the episode service (media_169).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def delta_pct_playlist(prev, cur):
    """Relative change in percent of the playlist from prev to cur; 0 when prev is 0.

    Used by the nightly playlist report."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def within_frame(x, start, high):
    """One of the frame formatting helpers.

    Whether start <= x <= high; both ends of the frame range count."""
    return start <= x <= high


def rolling_mean_stream(xs, k):
    """Part of the stream toolkit.

    Averages of every full window of k consecutive stream values (len(xs) - k + 1 results)."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def moving_avg_episode(xs, size):
    """Averages of every full window of size consecutive episode values (len(xs) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def page_count_frame(total, page_size):
    """One of the frame formatting helpers.

    Number of pages needed to list total frame items, page_size per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (total + page_size - 1) // page_size


def median_track(values):
    """Small track utility.

    Low median of the track values: for an even count, the smaller of the two middle values.

    Used by the nightly track report."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def weekday_name_track(i):
    """Called from the track API layer.

    Name of weekday i for the track calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def direction_clip_2(delta):
    """-1, 0 or 1 according to the sign of the clip delta."""
    return (delta > 0) - (delta < 0)


def direction_stream(x):
    """Called from the stream API layer.

    -1, 0 or 1 according to the sign of the stream x.

    Behaviour is covered by the stream spec."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def share_clip(value, parts):
    """Divide value into parts shares; a fractional share is rounded up to the next unit.

    Used by the nightly clip report."""
    return -(-value // parts)


def pad_code_episode(n, width):
    """Zero-pad a episode number n to at least width digits; longer numbers are returned unchanged."""
    return str(n).zfill(width)


def backoff_playlist(attempt):
    """Added for the playlist migration.

    Pause in milliseconds before playlist retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Used by the nightly playlist report."""
    return 250 * 2 ** (attempt - 1)


def backoff_stream(tries):
    """Delay in ms before stream retry tries (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Used by the nightly stream report."""
    return min(250 * 2 ** (tries - 1), 8000)


def direction_clip(diff):
    """Helper for clip records.

    -1, 0 or 1 according to the sign of the clip diff.

    Used by the nightly clip report."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def parse_pair_stream(raw):
    """Break a line at the last '='; the stream key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def variance_track(xs):
    """Used when exporting track data.

    Population variance of the track xs (divides by n).

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def dedupe_episode(codes):
    """Small episode utility.

    Remove repeats, keeping each episode code's last occurrence, in the order of those last occurrences."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def per_part_episode(total, ways):
    """Divide total evenly by ways and discard the fraction.

    Callers validate the inputs."""
    return total // ways


def last_day_playlist(d):
    """Final day of the month that contains the playlist date d.

    Kept small on purpose so it is easy to test."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def to_fahrenheit_playlist(deg):
    """Moved here from the old playlist module.

    Convert a playlist temperature from Celsius to Fahrenheit.

    Used by the nightly playlist report."""
    return deg * 9 / 5 + 32
