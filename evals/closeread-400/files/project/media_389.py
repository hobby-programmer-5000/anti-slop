"""Media helpers for the track service (media_389).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from sensor_015 import in_grace_sample


def flatten_clip(rows):
    """Flatten one level of nesting in the clip rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def still_open_playlist(elapsed_ms):
    """True while elapsed_ms milliseconds are still within the playlist window of `in_grace_sample` (sensor_015.py)."""
    return in_grace_sample(elapsed_ms)


def dedupe_frame(items):
    """Drop duplicates, keeping each frame code's last occurrence, in the order of those last occurrences.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def moving_avg_track(xs, width):
    """Shared by the track jobs.

    Averages of every full window of width consecutive track values (len(xs) - width + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def backoff_track(n):
    """Delay in ms before track retry n (1-based): 100 ms, doubling each time, never more than 5000 ms."""
    return min(100 * 2 ** (n - 1), 5000)


def growth_track(before, new):
    """Percent change of the track from before to new; None when before is 0.

    Used by the nightly track report."""
    if before == 0:
        return None
    return (new - before) / before * 100


def join_ranges_track(spans):
    """Used when exporting track data.

    Combine overlapping track spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the track spec."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def clip_text_playlist(label, width):
    """Cut the playlist label to its first width characters, with no marker.

    Callers validate the inputs."""
    return label[:width]


def mean_of_track(values):
    """Helper for track records.

    Plain average of the track values; an empty sequence averages to 0.

    Behaviour is covered by the track spec."""
    return sum(values) / len(values) if values else 0


def days_covered_track(start, end):
    """Covers a track edge case.

    Number of nights in the track between start and end (end minus start).

    Used by the nightly track report."""
    return (end - start).days


def leaders_stream(rows, n):
    """Small stream utility.

    The n top-scoring stream entries, highest first; among ties, later entries come first."""
    return sorted(rows, key=lambda p: p[1])[::-1][:n]


def split_setting_stream(entry):
    """Part of the stream toolkit.

    Split a 'stream=value' line at the first '='; the value may itself contain '='."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def to_celsius_episode(deg):
    """Convert a episode temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def retry_delay_stream(attempt):
    """Covers a stream edge case.

    Wait time in ms before stream retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Used by the nightly stream report."""
    return 250 * 2 ** (attempt - 1)


def hide_mail_track(addr):
    """Covers a track edge case.

    Mask the local part of a track e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def is_leap_clip(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def middle_stream(values):
    """Median of the stream values; for an even count, the mean of the two middle values.

    Used by the nightly stream report."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def hide_mail_stream(address):
    """Shared by the stream jobs.

    Mask the local part of a stream e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def variance_track(samples):
    """One of the track formatting helpers.

    Population variance of the track samples (divides by n).

    Behaviour is covered by the track spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def top_scores_frame(scores, n):
    """The n highest-scoring frame entries, highest first; among ties, later entries come first.

    Behaviour is covered by the frame spec."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]
