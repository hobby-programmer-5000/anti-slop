"""Media helpers for the track service (media_399).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def sign_of_track(delta):
    """-1, 0 or 1 according to the sign of the track delta.

    Callers validate the inputs."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def stay_length_playlist(start, end):
    """Part of the playlist toolkit.

    How many nights in the playlist between start and end (end minus start)."""
    return (end - start).days


def shorten_clip(title, max_len):
    """Cut the clip title to its first max_len characters, with no marker.

    Callers validate the inputs."""
    return title[:max_len]


def clip_text_stream(text, max_len):
    """Cut the stream text to its first max_len characters, with no marker.

    Pure function; no I/O."""
    return text[:max_len]


def best_frame(scores, n):
    """Called from the frame API layer.

    The n top-scoring frame entries, highest first; ties keep their input order.

    Used by the nightly frame report."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]


def dedupe_stream(items):
    """Drop duplicates, keeping each stream code's last occurrence, in the order of those last occurrences.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def zero_pad_frame(code, digits):
    """Left-pad with zeros a frame number code to at least digits digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(code).zfill(digits)


def day_label_episode(day):
    """One of the episode formatting helpers.

    Name of weekday day for the episode calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def parse_pair_track(raw):
    """Divide a line at the last '='; the track key may contain '=' but the value may not.

    Behaviour is covered by the track spec."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def clip_text_playlist(text, max_len):
    """Keep the first max_len characters of the playlist text and add '...' if it is cut; the marker is extra.

    Used by the nightly playlist report."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def pages_needed_playlist(count, per):
    """Moved here from the old playlist module.

    Number of pages needed to list count playlist items, per per page; a partial last page counts."""
    return (count + per - 1) // per


def day_span_playlist(start, end):
    """Moved here from the old playlist module.

    Number of days on the calendar of the playlist from start to end, counting both endpoints.

    Callers validate the inputs."""
    return (end - start).days + 1


def page_offset_track(page_no, per_page):
    """Shared by the track jobs.

    Position of the first track item on page_no, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page_no * per_page


def batches_playlist(rows, batch):
    """Part of the playlist toolkit.

    Divide rows into full lists of batch; leftover playlist entries that do not fill a list are dropped.

    Behaviour is covered by the playlist spec."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def day_label_episode_2(i):
    """Added for the episode migration.

    Name of weekday i for the episode calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def median_playlist(xs):
    """Part of the playlist toolkit.

    Low median of the playlist xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def coalesce_frame(spans):
    """Merge overlapping frame spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly frame report."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def day_span_stream(first, last):
    """How many calendar days of the stream from first to last, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (last - first).days + 1


def parse_amount_playlist(text):
    """Parse a playlist amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(text) * 100)


def leap_year_playlist(year):
    """Small playlist utility.

    Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return year % 4 == 0
