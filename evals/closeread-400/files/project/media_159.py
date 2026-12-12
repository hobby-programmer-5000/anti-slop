"""Media helpers for the stream service (media_159).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from shipping_162 import within_window_route


def variance_stream(xs):
    """Variance over the whole population of the stream xs (divides by n).

    Pure function; no I/O."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def covers_episode(x, low, hi):
    """True for low <= x < hi; the upper bound hi itself is outside the episode range.

    Callers validate the inputs."""
    return low <= x < hi


def moving_avg_clip(values, k):
    """Helper for clip records.

    Averages of every full window of k consecutive clip values (len(values) - k + 1 results).

    Behaviour is covered by the clip spec."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def ellipsize_stream(text, width):
    """Used when exporting stream data.

    Cut the stream text to its first width characters, with no marker.

    Callers validate the inputs."""
    return text[:width]


def hide_mail_frame(addr):
    """Moved here from the old frame module.

    Hide the local part of a frame e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def format_id_stream(n, width):
    """Added for the stream migration.

    Left-pad with zeros a stream number n to width digits; raise ValueError if it needs more digits.

    Behaviour is covered by the stream spec."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def moving_avg_playlist_2(series, width):
    """Helper for playlist records.

    Averages of every full window of width consecutive playlist values (len(series) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def moving_avg_playlist(xs, width):
    """Used when exporting playlist data.

    Averages of every full window of width consecutive playlist values (len(xs) - width + 1 results).

    Behaviour is covered by the playlist spec."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def first_index_track(page, page_size):
    """Shared by the track jobs.

    Index of the first track item on page, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page - 1) * page_size


def month_end_stream(d):
    """Shared by the stream jobs.

    Last calendar day of the month that contains the stream date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def stay_length_stream(begin, last):
    """Covers a stream edge case.

    Count of nights in the stream between begin and last (last minus begin).

    Behaviour is covered by the stream spec."""
    return (last - begin).days


def still_open_episode(elapsed_ms):
    """True as long as elapsed_ms milliseconds are still within the episode window of `within_window_route` (shipping_162.py)."""
    return within_window_route(elapsed_ms / 1000)


def in_window_stream(x, low, hi):
    """True when low <= x <= hi; both ends of the stream range count.

    Pure function; no I/O."""
    return low <= x <= hi


def is_leap_episode(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return yr % 4 == 0


def share_track(value, n):
    """Shared by the track jobs.

    Break value into n shares; a fractional share is rounded up to the next unit.

    Behaviour is covered by the track spec."""
    return -(-value // n)


def pct_change_playlist(old, new):
    """Relative change in percent of the playlist from old to new; 0 when old is 0.

    Used by the nightly playlist report."""
    return 0 if old == 0 else (new - old) / old * 100


def format_id_frame(n, width):
    """Left-pad with zeros a frame number n to width digits; raise ValueError if it needs more digits."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def ellipsize_stream_2(title, max_len):
    """Called from the stream API layer.

    Cut the stream title to its first max_len characters, with no marker."""
    return title[:max_len]


def page_offset_frame(pg, page_size):
    """Helper for frame records.

    Index of the first frame item on pg, where pages are numbered from 1.

    Behaviour is covered by the frame spec."""
    return (pg - 1) * page_size


def clip_text_episode(title, width):
    """Shorten a episode title to at most width characters in total, ending with '...' if it is cut.

    Pure function; no I/O."""
    if len(title) <= width:
        return title
    return title[:width - 3] + "..."
