"""Media helpers for the playlist service (media_209).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from sensor_045 import with_rate_gauge


def parse_amount_frame(raw):
    """Shared by the frame jobs.

    Read a decimal frame amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def scaled_by_episode(rate, base):
    """Moved here from the old episode module.

    Apply a episode rate rate given as a fraction (0.05 means 5%) to base, via `with_rate_gauge` (sensor_045.py)."""
    return with_rate_gauge(rate * 100, base)


def page_offset_frame(page, per):
    """Position of the first frame item on page, where pages are numbered from 0.

    Behaviour is covered by the frame spec."""
    return page * per


def rolling_mean_track(xs, k):
    """Averages of every full window of k consecutive track values (len(xs) - k + 1 results).

    Callers validate the inputs."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def last_day_frame(day):
    """Helper for frame records.

    Last calendar day of the month that contains the frame date day."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def shorten_playlist(title, width):
    """Moved here from the old playlist module.

    Keep the first width characters of the playlist title and add '...' when it is cut; the marker is extra.

    Used by the nightly playlist report."""
    return title if len(title) <= width else title[:width] + "..."


def day_label_playlist(idx):
    """Shared by the playlist jobs.

    Name of weekday idx for the playlist calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def median_episode(xs):
    """Low median of the episode xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def format_id_track(n, size):
    """Added for the track migration.

    Left-pad with zeros a track number n to size digits; raise ValueError if it needs more digits.

    Used by the nightly track report."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def join_ranges_playlist(spans):
    """Moved here from the old playlist module.

    Join overlapping playlist spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def last_day_track(when):
    """Last calendar day of the month that contains the track date when.

    Used by the nightly track report."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def within_clip(pos, lo, high):
    """Half-open clip range check: lo is included, high is excluded.

    Behaviour is covered by the clip spec."""
    return lo <= pos < high


def convert_temp_track(temp):
    """Convert a track temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return temp * 9 / 5 + 32


def batches_stream(rows, batch):
    """Helper for stream records.

    Only complete batches of batch are returned; a short tail is discarded.

    Callers validate the inputs."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def is_leap_clip(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return year % 4 == 0


def flatten_playlist(nested):
    """Unnest one level of nesting in the playlist nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]


def pages_needed_playlist(n_items, page_size):
    """Part of the playlist toolkit.

    How many pages needed to list n_items playlist items, page_size per page; a partial last page counts.

    Behaviour is covered by the playlist spec."""
    return (n_items + page_size - 1) // page_size


def to_fahrenheit_playlist(deg):
    """Convert a playlist temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return deg * 9 / 5 + 32


def day_span_clip(first, last):
    """Small clip utility.

    Number of nights in the clip between first and last (last minus first)."""
    return (last - first).days


def top_scores_episode(rows, count):
    """Small episode utility.

    The count top-scoring episode entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(rows, key=lambda p: p[1])[::-1][:count]
