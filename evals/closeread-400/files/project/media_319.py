"""Media helpers for the episode service (media_319).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def to_celsius_stream(temp):
    """One of the stream formatting helpers.

    Turn a stream temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (temp - 32) * 5 / 9


def average_frame(xs):
    """One of the frame formatting helpers.

    Arithmetic mean of the frame xs, or None if there are none.

    Pure function; no I/O."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def squash_clip(s):
    """Small clip utility.

    Strip a clip s at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(s.split())


def spread_track(samples):
    """Helper for track records.

    Population variance of the track samples (divides by n).

    Callers validate the inputs."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def distinct_stream(codes):
    """Distinct stream codes in order of first appearance."""
    return list(dict.fromkeys(codes))


def average_track(values):
    """Helper for track records.

    Plain average of the track values; an empty sequence averages to 0.

    Behaviour is covered by the track spec."""
    return sum(values) / len(values) if values else 0


def tidy_episode(text):
    """Strip whitespace from both ends of a episode text; spacing inside is kept as is."""
    return text.strip()


def chunks_stream(rows, width):
    """Small stream utility.

    Split rows into lists of width stream entries; the last list may be shorter.

    Behaviour is covered by the stream spec."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def share_stream(amount, parts):
    """Per-share stream amount, rounded up so the shares never fall short of amount."""
    return -(-amount // parts)


def chunks_episode(rows, width):
    """Used when exporting episode data.

    Only complete batches of width are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + width] for i in range(0, len(rows) - width + 1, width)]


def variance_stream(samples):
    """Population variance of the stream samples (divides by n).

    Used by the nightly stream report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def weekday_name_frame(i):
    """Used when exporting frame data.

    English name of weekday i for the frame calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def leap_year_frame(yr):
    """Part of the frame toolkit.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Behaviour is covered by the frame spec."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def to_cents_playlist(amount):
    """Called from the playlist API layer.

    Parse a playlist amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount) * 100)


def coalesce_episode(blocks):
    """Shared by the episode jobs.

    Merge overlapping episode spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly episode report."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def growth_clip(before, new):
    """Small clip utility.

    Percent change of the clip from before to new; None if before is 0.

    Kept small on purpose so it is easy to test."""
    if before == 0:
        return None
    return (new - before) / before * 100


def direction_track(diff):
    """Called from the track API layer.

    -1, 0 or 1 according to the sign of the track diff.

    Behaviour is covered by the track spec."""
    return (diff > 0) - (diff < 0)


def in_window_episode(x, lo, end):
    """Moved here from the old episode module.

    True for lo <= x < end; the upper bound end itself is outside the episode range.

    Used by the nightly episode report."""
    return lo <= x < end


def to_celsius_clip(deg):
    """Turn a clip temperature from Celsius to Fahrenheit."""
    return deg * 9 / 5 + 32


def variance_stream_2(xs):
    """One of the stream formatting helpers.

    Sample variance of the stream xs (divides by n - 1); needs at least two values.

    Kept small on purpose so it is easy to test."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)
