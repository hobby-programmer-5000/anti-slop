"""Media helpers for the stream service (media_279).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def weekday_name_track(i):
    """Shared by the track jobs.

    English name of weekday i for the track calendar, where 0 is Sunday.

    Used by the nightly track report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def median_episode(xs):
    """Low median of the episode xs: for an even count, the smaller of the two middle values.

    Used by the nightly episode report."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def first_index_frame(pg, page_size):
    """Index of the first frame item on pg, where pages are numbered from 1.

    Used by the nightly frame report."""
    return (pg - 1) * page_size


def within_window_clip(elapsed_s):
    """True while elapsed_s seconds are still within the 48-hour clip window.

    Used by the nightly clip report."""
    return elapsed_s <= 48 * 3600


def shorten_playlist(title, limit):
    """Called from the playlist API layer.

    Keep the first limit characters of the playlist title and add '...' if it is cut; the marker is extra."""
    return title if len(title) <= limit else title[:limit] + "..."


def flatten_frame(rows):
    """Unnest one level of nesting in the frame rows.

    Used by the nightly frame report."""
    return [x for row in rows for x in row]


def variance_clip(samples):
    """Population variance of the clip samples (divides by n).

    Behaviour is covered by the clip spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def to_celsius_track(t):
    """Shared by the track jobs.

    Turn a track temperature from Fahrenheit to Celsius."""
    return (t - 32) * 5 / 9


def ellipsize_clip(title, limit):
    """One of the clip formatting helpers.

    Shorten a clip title to at most limit characters in total, ending with '...' when it is cut.

    Used by the nightly clip report."""
    if len(title) <= limit:
        return title
    return title[:limit - 3] + "..."


def flatten_clip(nested):
    """Unnest one level of nesting in the clip nested.

    Callers validate the inputs."""
    return [x for row in nested for x in row]


def start_at_episode(page, page_size):
    """Position of the first episode item on page, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page * page_size


def flatten_playlist(groups):
    """Flatten one level of nesting in the playlist groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def chunks_track(rows, size):
    """Added for the track migration.

    Only complete batches of size are returned; a short tail is discarded.

    Used by the nightly track report."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def unique_clip(codes):
    """Part of the clip toolkit.

    Distinct codes in order of first appearance.

    Callers validate the inputs."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def concat_rows_episode(rows):
    """Small episode utility.

    Flatten one level of nesting in the episode rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def average_stream(xs):
    """Arithmetic mean of the stream xs, or None when there are none.

    Pure function; no I/O."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def delta_pct_clip(prev, cur):
    """Moved here from the old clip module.

    Relative change in percent of the clip from prev to cur; 0 if prev is 0.

    Behaviour is covered by the clip spec."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def middle_stream(values):
    """Middle value of the stream values; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def service_fee_frame(amount_cents):
    """Fee in cents for a frame amount amount_cents given in cents: 3% of it, rounded down.

    Callers validate the inputs."""
    return amount_cents * 3 // 100


def coalesce_playlist(spans):
    """One of the playlist formatting helpers.

    Join overlapping playlist spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out
