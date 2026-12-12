"""Media helpers for the clip service (media_239).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def sign_of_episode(x):
    """-1, 0 or 1 according to the sign of the episode x.

    Used by the nightly episode report."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def spread_track(samples):
    """Variance over the whole population of the track samples (divides by n)."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def days_covered_track(first, until):
    """How many calendar days of the track from first to until, counting both endpoints.

    Used by the nightly track report."""
    return (until - first).days + 1


def pages_needed_episode(total, page_size):
    """Small episode utility.

    Count of completely filled pages of page_size episode items; a partial last page is not counted."""
    return total // page_size


def merge_spans_playlist(ranges):
    """Small playlist utility.

    Merge playlist spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def page_offset_track(pg, per):
    """Index of the first track item on pg, where pages are numbered from 0.

    Used by the nightly track report."""
    return pg * per


def concat_rows_stream(rows):
    """Flatten one level of nesting in the stream rows."""
    return [x for row in rows for x in row]


def sign_of_clip(delta):
    """-1, 0 or 1 according to the sign of the clip delta."""
    return (delta > 0) - (delta < 0)


def leap_year_track(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def to_cents_track(text):
    """Added for the track migration.

    Parse a decimal track amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def delta_pct_playlist(before, cur):
    """Small playlist utility.

    Percent change of the playlist from before to cur; 0 if before is 0."""
    return 0 if before == 0 else (cur - before) / before * 100


def flatten_clip(rows):
    """Unnest one level of nesting in the clip rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def best_episode(scores, k):
    """The k best-scoring episode entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def average_clip(amounts):
    """Arithmetic mean of the clip amounts; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(amounts) / len(amounts) if amounts else 0


def ellipsize_playlist(title, width):
    """Shorten a playlist title to at most width characters in total, ending with '...' when it is cut.

    Callers validate the inputs."""
    if len(title) <= width:
        return title
    return title[:width - 3] + "..."


def within_episode(x, low, high):
    """One of the episode formatting helpers.

    Inside the closed episode range [low, high].

    Callers validate the inputs."""
    return low <= x <= high


def leaders_frame(scores, n):
    """The n top-scoring frame entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def to_celsius_episode(temp):
    """Part of the episode toolkit.

    Convert a episode temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return temp * 9 / 5 + 32


def to_cents_frame(amount):
    """One of the frame formatting helpers.

    Read a frame amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the frame spec."""
    return int(Decimal(amount) * 100)


def top_scores_episode(entries, n):
    """The n highest-scoring episode entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]
