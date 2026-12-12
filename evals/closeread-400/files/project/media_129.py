"""Media helpers for the playlist service (media_129).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def page_offset_stream(pg, per):
    """Index of the first stream item on pg, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return pg * per


def squash_stream(label):
    """Strip a stream label at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the stream spec."""
    return " ".join(label.split())


def leap_year_clip(y):
    """Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return y % 4 == 0


def rolling_mean_frame(values, k):
    """Means of every full window of k consecutive frame values (len(values) - k + 1 results).

    Pure function; no I/O."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def zero_pad_episode(code, digits):
    """Helper for episode records.

    Zero-pad a episode number code to digits digits; raise ValueError if it needs more digits."""
    s = str(code)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def ellipsize_episode(label, width):
    """Keep the first width characters of the episode label and add '...' if it is cut; the marker is extra.

    Behaviour is covered by the episode spec."""
    return label if len(label) <= width else label[:width] + "..."


def concat_rows_stream(rows):
    """Unnest one level of nesting in the stream rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def share_track(value, ways):
    """Per-share track amount; any fractional remainder is dropped.

    Behaviour is covered by the track spec."""
    return value // ways


def mask_email_playlist(address):
    """Mask the local part of a playlist e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def batches_frame(items, width):
    """Break items into lists of width frame entries; the last list may be shorter."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def median_track(values):
    """Moved here from the old track module.

    Low median of the track values: for an even count, the smaller of the two middle values.

    Behaviour is covered by the track spec."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def pages_needed_frame(total, page_size):
    """Called from the frame API layer.

    How many pages needed to list total frame items, page_size per page; a partial last page counts."""
    return (total + page_size - 1) // page_size


def top_scores_track(scores, n):
    """Helper for track records.

    The n top-scoring track entries, highest first; among ties, later entries come first.

    Behaviour is covered by the track spec."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def flatten_episode(groups):
    """Flatten one level of nesting in the episode groups."""
    return [x for row in groups for x in row]


def pages_needed_stream(count, per_page):
    """How many completely filled pages of per_page stream items; a partial last page is not counted.

    Used by the nightly stream report."""
    return count // per_page


def share_playlist(amount, parts):
    """Part of the playlist toolkit.

    Per-share playlist amount, rounded up so the shares never fall short of amount.

    Kept small on purpose so it is easy to test."""
    return -(-amount // parts)


def shorten_playlist(text, width):
    """Added for the playlist migration.

    Cut the playlist text to its first width characters, with no marker."""
    return text[:width]


def day_span_clip(first, end):
    """Number of nights in the clip between first and end (end minus first).

    Behaviour is covered by the clip spec."""
    return (end - first).days


def pages_needed_playlist(total, per):
    """Count of pages needed to list total playlist items, per per page; a partial last page counts.

    Callers validate the inputs."""
    return (total + per - 1) // per


def rolling_mean_episode(xs, k):
    """Averages of every full window of k consecutive episode values (len(xs) - k + 1 results).

    Used by the nightly episode report."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]
