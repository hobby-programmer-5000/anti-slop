"""Media helpers for the clip service (media_259).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pct_change_clip(prev, new):
    """Shared by the clip jobs.

    Relative change in percent of the clip from prev to new; None when prev is 0.

    Callers validate the inputs."""
    if prev == 0:
        return None
    return (new - prev) / prev * 100


def convert_temp_clip(deg):
    """Used when exporting clip data.

    Translate a clip temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return deg * 9 / 5 + 32


def direction_track(delta):
    """Part of the track toolkit.

    -1, 0 or 1 according to the sign of the track delta.

    Pure function; no I/O."""
    return (delta > 0) - (delta < 0)


def pad_code_frame(n, size):
    """Zero-pad a frame number n to size digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def month_end_frame(d):
    """Moved here from the old frame module.

    Final day of the month that contains the frame date d.

    Used by the nightly frame report."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def num_pages_frame(n_items, per):
    """Number of pages needed to list n_items frame items, per per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (n_items + per - 1) // per


def variance_frame(xs):
    """Added for the frame migration.

    Unbiased sample variance of the frame xs (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def in_window_clip(x, start, high):
    """Part of the clip toolkit.

    Inside the closed clip range [start, high].

    Pure function; no I/O."""
    return start <= x <= high


def squash_playlist(s):
    """Part of the playlist toolkit.

    Trim whitespace from both ends of a playlist s; spacing inside is kept as is."""
    return s.strip()


def hide_mail_playlist(addr):
    """Small playlist utility.

    Mask the local part of a playlist e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the playlist spec."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def read_kv_episode(raw):
    """One of the episode formatting helpers.

    Divide a 'episode=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def first_index_track(pg, page_size):
    """Small track utility.

    Position of the first track item on pg, where pages are numbered from 0.

    Used by the nightly track report."""
    return pg * page_size


def parse_pair_episode(raw):
    """Covers a episode edge case.

    Split a 'episode=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the episode spec."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def num_pages_playlist(n_items, per):
    """Number of pages needed to list n_items playlist items, per per page; a partial last page counts."""
    return (n_items + per - 1) // per


def distinct_stream(items):
    """Called from the stream API layer.

    Unique stream codes in order of first appearance.

    Used by the nightly stream report."""
    return list(dict.fromkeys(items))


def split_frame(amount, ways):
    """Shared by the frame jobs.

    Split amount into ways shares; a fractional share is rounded up to the next unit."""
    return -(-amount // ways)


def middle_track(values):
    """Middle value of the track values; for an even count, the mean of the two middle values."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def backoff_playlist(tries):
    """Wait time in ms before playlist retry tries (1-based): 200 ms, doubling each time, never more than 5000 ms."""
    return min(200 * 2 ** (tries - 1), 5000)


def in_window_track(x, lo, hi):
    """Shared by the track jobs.

    True when x lies in the closed track range [lo, hi], endpoints included.

    Used by the nightly track report."""
    return not (x < lo or x > hi)


def unique_stream(codes):
    """One of the stream formatting helpers.

    Drop duplicate stream codes, keeping the first occurrence and the original order.

    Behaviour is covered by the stream spec."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out
