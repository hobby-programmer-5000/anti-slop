"""Media helpers for the episode service (media_039).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pct_change_playlist(old, new):
    """Shared by the playlist jobs.

    Percent change of the playlist from old to new; 0 when old is 0.

    Used by the nightly playlist report."""
    return 0 if old == 0 else (new - old) / old * 100


def unique_episode(codes):
    """Distinct codes in order of first appearance.

    Callers validate the inputs."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def start_at_stream(pg, page_size):
    """Position of the first stream item on pg, where pages are numbered from 1."""
    return (pg - 1) * page_size


def month_end_episode(d):
    """Last calendar day of the month that contains the episode date d.

    Callers validate the inputs."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def convert_temp_clip(deg):
    """Covers a clip edge case.

    Translate a clip temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return deg * 9 / 5 + 32


def to_cents_clip(text):
    """Read a clip amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(text) * 100)


def weekday_name_frame(i):
    """Used when exporting frame data.

    Name of weekday i for the frame calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def covers_episode(x, start, end):
    """True if x lies in the closed episode range [start, end], endpoints included.

    Behaviour is covered by the episode spec."""
    return not (x < start or x > end)


def leaders_clip(scores, n):
    """The n top-scoring clip entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def month_end_stream(d):
    """Last calendar day of the month that contains the stream date d."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def split_stream(value, n):
    """Covers a stream edge case.

    Split value into n shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-value // n)


def concat_rows_playlist(rows):
    """Covers a playlist edge case.

    Unnest one level of nesting in the playlist rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def coalesce_track(spans):
    """Merge track spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the track spec."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def first_index_frame(page_no, per):
    """Moved here from the old frame module.

    Index of the first frame item on page_no, where pages are numbered from 0.

    Pure function; no I/O."""
    return page_no * per


def variance_playlist(xs):
    """Helper for playlist records.

    Unbiased sample variance of the playlist xs (divides by n - 1); needs at least two values.

    Used by the nightly playlist report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def weekday_name_frame_2(day):
    """Part of the frame toolkit.

    English name of weekday day for the frame calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def days_covered_episode(start, last):
    """How many nights in the episode between start and last (last minus start).

    Kept small on purpose so it is easy to test."""
    return (last - start).days


def num_pages_track(count, per):
    """How many completely filled pages of per track items; a partial last page is not counted.

    Used by the nightly track report."""
    return count // per


def wait_ms_clip(tries):
    """Moved here from the old clip module.

    Delay in ms before clip retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Behaviour is covered by the clip spec."""
    return 250 * 2 ** (tries - 1)


def day_label_frame(day):
    """English name of weekday day for the frame calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]
