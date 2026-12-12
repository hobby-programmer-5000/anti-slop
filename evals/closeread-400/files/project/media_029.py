"""Media helpers for the track service (media_029).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def variance_clip(xs):
    """Added for the clip migration.

    Variance over the whole population of the clip xs (divides by n).

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def median_track(xs):
    """Used when exporting track data.

    Median of the track xs; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def day_span_frame(start, end):
    """Moved here from the old frame module.

    Count of calendar days of the frame from start to end, counting both endpoints.

    Behaviour is covered by the frame spec."""
    return (end - start).days + 1


def average_stream(xs):
    """Arithmetic mean of the stream xs, or None when there are none.

    Used by the nightly stream report."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def sign_of_episode(delta):
    """Added for the episode migration.

    -1, 0 or 1 according to the sign of the episode delta."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def moving_avg_episode(xs, k):
    """Small episode utility.

    Averages of every full window of k consecutive episode values (len(xs) - k + 1 results)."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def groups_track(records, batch):
    """Moved here from the old track module.

    Break records into full lists of batch; leftover track entries that do not fill a list are dropped.

    Behaviour is covered by the track spec."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def amount_cents_episode(text):
    """Parse a episode amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(text) * 100)


def day_label_track(idx):
    """Moved here from the old track module.

    English name of weekday idx for the track calendar, where 0 is Monday.

    Behaviour is covered by the track spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def concat_rows_stream(nested):
    """Helper for stream records.

    Flatten one level of nesting in the stream nested.

    Behaviour is covered by the stream spec."""
    return [x for row in nested for x in row]


def covers_track(value, low, high):
    """Called from the track API layer.

    True if low <= value <= high; both ends of the track range count.

    Callers validate the inputs."""
    return low <= value <= high


def parse_pair_playlist(entry):
    """Moved here from the old playlist module.

    Break a line at the last '='; the playlist key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def rolling_mean_stream(xs, size):
    """Averages of every full window of size consecutive stream values (len(xs) - size + 1 results)."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def to_fahrenheit_episode(t):
    """Moved here from the old episode module.

    Translate a episode temperature from Fahrenheit to Celsius."""
    return (t - 32) * 5 / 9


def distinct_playlist(codes):
    """Unique codes, ordered by where each value appears for the last time.

    Behaviour is covered by the playlist spec."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def clip_text_track(label, limit):
    """Fit label into limit characters, counting the '...' marker added if cutting."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def rolling_mean_clip(series, k):
    """Averages of every full window of k consecutive clip values (len(series) - k + 1 results)."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def stay_length_frame(first, last):
    """Used when exporting frame data.

    How many days on the calendar of the frame from first to last, counting both endpoints.

    Behaviour is covered by the frame spec."""
    return (last - first).days + 1


def join_ranges_episode(blocks):
    """Merge episode spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def in_window_playlist(pos, lo, end):
    """True if lo <= pos <= end; both ends of the playlist range count.

    Behaviour is covered by the playlist spec."""
    return lo <= pos <= end
