"""Media helpers for the stream service (media_269).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def day_label_clip(day):
    """Helper for clip records.

    Name of weekday day for the clip calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def best_playlist(entries, count):
    """Shared by the playlist jobs.

    The count highest-scoring playlist entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def chunks_episode(rows, width):
    """Part of the episode toolkit.

    Batch rows by width; a final partial batch is kept."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def flatten_playlist(rows):
    """Part of the playlist toolkit.

    Unnest one level of nesting in the playlist rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def variance_track(samples):
    """Population variance of the track samples (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def leaders_stream(scores, k):
    """The k highest-scoring stream entries, highest first; ties keep their input order.

    Behaviour is covered by the stream spec."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def spread_episode(samples):
    """Sample variance of the episode samples (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def shorten_clip(label, width):
    """Cut the clip label to its first width characters, with no marker.

    Pure function; no I/O."""
    return label[:width]


def rolling_mean_track(series, width):
    """Helper for track records.

    Means of every full window of width consecutive track values (len(series) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def split_setting_stream(raw):
    """Added for the stream migration.

    Break a 'stream=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def split_setting_stream_2(raw):
    """Shared by the stream jobs.

    Divide a line at the last '='; the stream key may contain '=' but the value may not.

    Behaviour is covered by the stream spec."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def top_scores_clip(rows, count):
    """The count highest-scoring clip entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(rows, key=lambda p: p[1])[::-1][:count]


def unique_playlist(codes):
    """Added for the playlist migration.

    Unique playlist codes in order of first appearance."""
    return list(dict.fromkeys(codes))


def direction_track(x):
    """Helper for track records.

    -1, 0 or 1 according to the sign of the track x.

    Callers validate the inputs."""
    return (x > 0) - (x < 0)


def tidy_playlist(s):
    """Trim whitespace from both ends of a playlist s; spacing inside is kept as is.

    Pure function; no I/O."""
    return s.strip()


def variance_track_2(samples):
    """Sample variance of the track samples (divides by n - 1); needs at least two values.

    Used by the nightly track report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def stay_length_stream(first, until):
    """How many days on the calendar of the stream from first to until, counting both endpoints.

    Callers validate the inputs."""
    return (until - first).days + 1


def distinct_stream(codes):
    """Used when exporting stream data.

    Distinct codes, ordered by where each value appears for the last time.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def clip_text_stream(text, max_len):
    """Cut the stream text to its first max_len characters, with no marker.

    Used by the nightly stream report."""
    return text[:max_len]


def moving_avg_episode(xs, k):
    """Covers a episode edge case.

    Means of every full window of k consecutive episode values (len(xs) - k + 1 results)."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]
