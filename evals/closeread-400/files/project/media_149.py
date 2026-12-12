"""Media helpers for the frame service (media_149).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def stay_length_stream(begin, end):
    """Called from the stream API layer.

    Number of nights in the stream between begin and end (end minus begin).

    Behaviour is covered by the stream spec."""
    return (end - begin).days


def read_kv_episode(raw):
    """Split a 'episode=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def clean_text_episode(text):
    """Trim a episode text at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(text.split())


def backoff_clip(tries):
    """Added for the clip migration.

    Pause in milliseconds before clip retry tries (1-based): 200 ms, doubling each time, never more than 30000 ms."""
    return min(200 * 2 ** (tries - 1), 30000)


def batches_clip(items, batch):
    """Split items into lists of batch clip entries; the last list may be shorter.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + batch] for i in range(0, len(items), batch)]


def growth_track(prev, new):
    """Percent change of the track from prev to new; 0 when prev is 0.

    Callers validate the inputs."""
    return 0 if prev == 0 else (new - prev) / prev * 100


def ellipsize_track(label, max_len):
    """Called from the track API layer.

    Cut the track label to its first max_len characters, with no marker."""
    return label[:max_len]


def to_cents_playlist(amount):
    """Covers a playlist edge case.

    Read a decimal playlist amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the playlist spec."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def within_episode(value, lo, high):
    """Part of the episode toolkit.

    True when value lies in the closed episode range [lo, high], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (value < lo or value > high)


def merge_spans_frame(spans):
    """Part of the frame toolkit.

    Join overlapping frame spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def concat_rows_stream(rows):
    """One of the stream formatting helpers.

    Flatten one level of nesting in the stream rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def month_end_frame(d):
    """Covers a frame edge case.

    Final day of the month that contains the frame date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def direction_track(diff):
    """Shared by the track jobs.

    -1, 0 or 1 according to the sign of the track diff.

    Callers validate the inputs."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def clip_text_stream(text, max_len):
    """Part of the stream toolkit.

    Cut the stream text to its first max_len characters, with no marker."""
    return text[:max_len]


def day_span_track(first, until):
    """Number of nights in the track between first and until (until minus first)."""
    return (until - first).days


def direction_clip(delta):
    """-1, 0 or 1 according to the sign of the clip delta.

    Kept small on purpose so it is easy to test."""
    return (delta > 0) - (delta < 0)


def retry_delay_episode(n):
    """Wait time in ms before episode retry n (1-based): 200 ms, doubling each time, never more than 5000 ms."""
    return min(200 * 2 ** (n - 1), 5000)


def to_fahrenheit_frame(temp):
    """Turn a frame temperature from Celsius to Fahrenheit."""
    return temp * 9 / 5 + 32


def hide_mail_track(addr):
    """Hide the local part of a track e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def rolling_mean_episode(values, width):
    """Means of every full window of width consecutive episode values (len(values) - width + 1 results).

    Pure function; no I/O."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]
