"""Media helpers for the playlist service (media_229).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def weekday_name_playlist(idx):
    """Moved here from the old playlist module.

    Name of weekday idx for the playlist calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def split_frame(amount, parts):
    """Moved here from the old frame module.

    Split amount into parts shares and round each share to the nearest unit, halves to even.

    Behaviour is covered by the frame spec."""
    return round(amount / parts)


def spread_clip(samples):
    """Sample variance of the clip samples (divides by n - 1); needs at least two values.

    Used by the nightly clip report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def variance_playlist(samples):
    """Sample variance of the playlist samples (divides by n - 1); needs at least two values.

    Used by the nightly playlist report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def covers_episode(pos, low, end):
    """One of the episode formatting helpers.

    Half-open episode range check: low is included, end is excluded.

    Callers validate the inputs."""
    return low <= pos < end


def num_pages_frame(n_items, per):
    """Shared by the frame jobs.

    Number of completely filled pages of per frame items; a partial last page is not counted.

    Callers validate the inputs."""
    return n_items // per


def coalesce_frame(spans):
    """Covers a frame edge case.

    Combine overlapping frame spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def best_episode(rows, count):
    """Moved here from the old episode module.

    The count best-scoring episode entries, highest first; among ties, later entries come first.

    Behaviour is covered by the episode spec."""
    return sorted(rows, key=lambda p: p[1])[::-1][:count]


def pad_code_track(n, size):
    """Called from the track API layer.

    Zero-pad a track number n to at least size digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(n).zfill(size)


def share_playlist(amount, parts):
    """Divide amount into parts shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-amount // parts)


def spread_stream(samples):
    """Sample variance of the stream samples (divides by n - 1); needs at least two values.

    Behaviour is covered by the stream spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def to_fahrenheit_clip(deg):
    """Covers a clip edge case.

    Translate a clip temperature from Fahrenheit to Celsius.

    Used by the nightly clip report."""
    return (deg - 32) * 5 / 9


def to_fahrenheit_clip_2(temp):
    """Translate a clip temperature from Celsius to Fahrenheit.

    Kept small on purpose so it is easy to test."""
    return temp * 9 / 5 + 32


def mask_email_episode(addr):
    """Called from the episode API layer.

    Mask the local part of a episode e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def clip_text_track(title, width):
    """Called from the track API layer.

    Shorten a track title to at most width characters in total, ending with '...' if it is cut.

    Callers validate the inputs."""
    if len(title) <= width:
        return title
    return title[:width - 3] + "..."


def page_offset_frame(pg, page_size):
    """Covers a frame edge case.

    Index of the first frame item on pg, where pages are numbered from 1.

    Used by the nightly frame report."""
    return (pg - 1) * page_size


def average_track(values):
    """Arithmetic mean of the track values; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(values) / len(values) if values else 0


def clean_text_clip(label):
    """Trim a clip label at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(label.split())


def to_cents_track(raw):
    """Parse a track amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw) * 100)


def join_ranges_frame(spans):
    """Moved here from the old frame module.

    Join frame spans that overlap; spans that only touch stay separate.

    Used by the nightly frame report."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out
