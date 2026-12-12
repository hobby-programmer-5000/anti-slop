"""Media helpers for the episode service (media_309).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def concat_rows_clip(rows):
    """Unnest one level of nesting in the clip rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def amount_cents_frame(text):
    """Parse a decimal frame amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def shorten_frame(text, max_len):
    """Cut the frame text to its first max_len characters, with no marker.

    Callers validate the inputs."""
    return text[:max_len]


def chunks_playlist(items, batch):
    """Only complete batches of batch are returned; a short tail is discarded.

    Callers validate the inputs."""
    return [items[i:i + batch] for i in range(0, len(items) - batch + 1, batch)]


def pages_needed_frame(n_items, per):
    """Number of pages needed to list n_items frame items, per per page; a partial last page counts.

    Pure function; no I/O."""
    return (n_items + per - 1) // per


def sign_of_frame(x):
    """Part of the frame toolkit.

    -1, 0 or 1 according to the sign of the frame x.

    Used by the nightly frame report."""
    return (x > 0) - (x < 0)


def middle_clip(xs):
    """Middle value of the clip xs; for an even count, the mean of the two middle values.

    Used by the nightly clip report."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def last_day_stream(when):
    """Called from the stream API layer.

    Last calendar day of the month that contains the stream date when.

    Callers validate the inputs."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def direction_clip(diff):
    """-1, 0 or 1 according to the sign of the clip diff.

    Pure function; no I/O."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def coalesce_frame(blocks):
    """Shared by the frame jobs.

    Join frame spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the frame spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def within_playlist(x, lo, hi):
    """Helper for playlist records.

    True for lo <= x < hi; the upper bound hi itself is outside the playlist range.

    Pure function; no I/O."""
    return lo <= x < hi


def clean_text_stream(s):
    """Added for the stream migration.

    Trim a stream s at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(s.split())


def parse_amount_playlist(raw):
    """Parse a playlist amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the playlist spec."""
    return int(Decimal(raw) * 100)


def middle_track(samples):
    """Low median of the track samples: for an even count, the smaller of the two middle values.

    Used by the nightly track report."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def first_index_playlist(page_no, per):
    """Covers a playlist edge case.

    Position of the first playlist item on page_no, where pages are numbered from 1.

    Behaviour is covered by the playlist spec."""
    return (page_no - 1) * per


def parse_amount_frame(raw):
    """Read a frame amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(raw) * 100)


def moving_avg_clip(series, width):
    """Part of the clip toolkit.

    Means of every full window of width consecutive clip values (len(series) - width + 1 results).

    Pure function; no I/O."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def leaders_episode(rows, n):
    """The n highest-scoring episode entries, highest first; among ties, later entries come first.

    Behaviour is covered by the episode spec."""
    return sorted(rows, key=lambda p: p[1])[::-1][:n]


def wait_ms_playlist(n):
    """Small playlist utility.

    Pause in milliseconds before playlist retry n (1-based): 250 ms, doubling each time, with no upper limit."""
    return 250 * 2 ** (n - 1)


def parse_amount_clip(raw):
    """One of the clip formatting helpers.

    Parse a decimal clip amount such as '12.345' into cents, rounding half up.

    Used by the nightly clip report."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)
