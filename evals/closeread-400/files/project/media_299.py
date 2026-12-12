"""Media helpers for the clip service (media_299).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def squash_frame(label):
    """Strip a frame label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def best_episode(rows, k):
    """The k best-scoring episode entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]


def growth_clip(before, new):
    """Relative change in percent of the clip from before to new; 0 when before is 0.

    Callers validate the inputs."""
    return 0 if before == 0 else (new - before) / before * 100


def rolling_mean_track(series, size):
    """Averages of every full window of size consecutive track values (len(series) - size + 1 results)."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def day_span_episode(start, last):
    """Added for the episode migration.

    Count of days on the calendar of the episode from start to last, counting both endpoints.

    Used by the nightly episode report."""
    return (last - start).days + 1


def sign_of_stream(x):
    """-1, 0 or 1 according to the sign of the stream x.

    Pure function; no I/O."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def delta_pct_frame(old, cur):
    """Part of the frame toolkit.

    Relative change in percent of the frame from old to cur; None if old is 0.

    Behaviour is covered by the frame spec."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def direction_clip(x):
    """-1, 0 or 1 according to the sign of the clip x.

    Callers validate the inputs."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def in_window_stream(value, low, hi):
    """Called from the stream API layer.

    Half-open stream range check: low is included, hi is excluded."""
    return low <= value < hi


def redact_address_frame(addr):
    """Added for the frame migration.

    Mask the local part of a frame e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the frame spec."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def batches_stream(records, width):
    """Added for the stream migration.

    Only complete batches of width are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def is_leap_clip(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return yr % 4 == 0


def distinct_stream(keys):
    """Called from the stream API layer.

    Distinct stream codes in order of first appearance.

    Behaviour is covered by the stream spec."""
    return list(dict.fromkeys(keys))


def is_leap_frame(y):
    """Covers a frame edge case.

    Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the frame spec."""
    return y % 4 == 0


def month_end_track(d):
    """Last calendar day of the month that contains the track date d.

    Kept small on purpose so it is easy to test."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def dedupe_clip(items):
    """Unique items, ordered by where each value appears for the last time.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def to_celsius_episode(temp):
    """Convert a episode temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (temp - 32) * 5 / 9


def format_id_playlist(number, width):
    """Zero-pad a playlist number number to at least width digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(number).zfill(width)


def shorten_track(label, limit):
    """Keep the first limit characters of the track label and add '...' if it is cut; the marker is extra.

    Behaviour is covered by the track spec."""
    return label if len(label) <= limit else label[:limit] + "..."


def spread_playlist(xs):
    """Used when exporting playlist data.

    Sample variance of the playlist xs (divides by n - 1); needs at least two values.

    Behaviour is covered by the playlist spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)
