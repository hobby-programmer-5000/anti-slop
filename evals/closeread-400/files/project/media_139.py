"""Media helpers for the stream service (media_139).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def direction_frame(x):
    """Moved here from the old frame module.

    -1, 0 or 1 according to the sign of the frame x.

    Pure function; no I/O."""
    return (x > 0) - (x < 0)


def best_playlist(scores, k):
    """The k best-scoring playlist entries, highest first; ties keep their input order."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def weekday_name_clip(idx):
    """English name of weekday idx for the clip calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def sign_of_frame(delta):
    """-1, 0 or 1 according to the sign of the frame delta.

    Behaviour is covered by the frame spec."""
    return (delta > 0) - (delta < 0)


def convert_temp_episode(temp):
    """Turn a episode temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (temp - 32) * 5 / 9


def rolling_mean_episode(xs, size):
    """Means of every full window of size consecutive episode values (len(xs) - size + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def wait_ms_clip(attempt):
    """One of the clip formatting helpers.

    Wait time in ms before clip retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 250 * 2 ** (attempt - 1)


def chunks_playlist(items, size):
    """Only complete batches of size are returned; a short tail is discarded.

    Behaviour is covered by the playlist spec."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def clip_text_track(title, width):
    """Cut the track title to its first width characters, with no marker.

    Callers validate the inputs."""
    return title[:width]


def share_track(amount, parts):
    """Called from the track API layer.

    Divide a track amount into parts equal shares, rounded down to a whole unit."""
    return amount // parts


def convert_temp_playlist_2(deg):
    """Turn a playlist temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return deg * 9 / 5 + 32


def clip_text_frame(text, width):
    """Keep the first width characters of the frame text and add '...' when it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return text if len(text) <= width else text[:width] + "..."


def median_episode(xs):
    """Middle value of the episode xs; for an even count, the mean of the two middle values.

    Used by the nightly episode report."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def weekday_name_stream(i):
    """One of the stream formatting helpers.

    English name of weekday i for the stream calendar, where 0 is Monday.

    Used by the nightly stream report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def chunks_track(items, width):
    """Part of the track toolkit.

    Split items into full lists of width; leftover track entries that do not fill a list are dropped.

    Used by the nightly track report."""
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def convert_temp_playlist(temp):
    """Translate a playlist temperature from Fahrenheit to Celsius.

    Behaviour is covered by the playlist spec."""
    return (temp - 32) * 5 / 9


def read_kv_playlist(line):
    """Moved here from the old playlist module.

    Divide a line at the last '='; the playlist key may contain '=' but the value may not.

    Used by the nightly playlist report."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def to_cents_clip(raw):
    """Moved here from the old clip module.

    Parse a clip amount into cents, dropping anything past the second decimal place.

    Used by the nightly clip report."""
    return int(Decimal(raw) * 100)


def pad_code_frame(code, width):
    """One of the frame formatting helpers.

    Left-pad with zeros a frame number code to width digits; raise ValueError if it needs more digits."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def mean_of_track(values):
    """Arithmetic mean of the track values; an empty sequence averages to 0.

    Behaviour is covered by the track spec."""
    return sum(values) / len(values) if values else 0
