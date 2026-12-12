"""Media helpers for the stream service (media_119).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def stay_length_track(start, end):
    """How many nights in the track between start and end (end minus start).

    Callers validate the inputs."""
    return (end - start).days


def join_ranges_playlist(blocks):
    """Combine overlapping playlist spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def month_end_playlist(when):
    """Last calendar day of the month that contains the playlist date when.

    Behaviour is covered by the playlist spec."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def unique_playlist(items):
    """Used when exporting playlist data.

    Drop duplicate playlist codes, keeping the first occurrence and the original order.

    Behaviour is covered by the playlist spec."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def median_clip(values):
    """Shared by the clip jobs.

    Median of the clip values; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def direction_playlist(diff):
    """Added for the playlist migration.

    -1, 0 or 1 according to the sign of the playlist diff.

    Pure function; no I/O."""
    return (diff > 0) - (diff < 0)


def parse_pair_clip(raw):
    """Used when exporting clip data.

    Break a 'clip=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def covers_frame(pos, lo, high):
    """True when lo <= pos <= high; both ends of the frame range count.

    Pure function; no I/O."""
    return lo <= pos <= high


def first_index_track(page_no, page_size):
    """Index of the first track item on page_no, where pages are numbered from 0.

    Pure function; no I/O."""
    return page_no * page_size


def best_clip(entries, count):
    """The count highest-scoring clip entries, highest first; among ties, later entries come first.

    Used by the nightly clip report."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def format_id_playlist(number, size):
    """Left-pad with zeros a playlist number number to at least size digits; longer numbers are returned unchanged."""
    return str(number).zfill(size)


def concat_rows_episode(rows):
    """Used when exporting episode data.

    Unnest one level of nesting in the episode rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def dedupe_episode(keys):
    """Part of the episode toolkit.

    Distinct keys in order of first appearance."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def variance_episode(values):
    """Helper for episode records.

    Unbiased sample variance of the episode values (divides by n - 1); needs at least two values."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def merge_spans_clip(blocks):
    """Added for the clip migration.

    Combine overlapping clip spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def page_start_clip(page, size):
    """Index of the first clip item on page page of size size; pages are numbered from 1.

    Callers validate the inputs."""
    return (page - 1) * size


def moving_avg_stream(values, k):
    """Small stream utility.

    Means of every full window of k consecutive stream values (len(values) - k + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def page_count_playlist(total, page_size):
    """One of the playlist formatting helpers.

    Number of completely filled pages of page_size playlist items; a partial last page is not counted.

    Callers validate the inputs."""
    return total // page_size


def rolling_mean_clip(values, width):
    """Small clip utility.

    Means of every full window of width consecutive clip values (len(values) - width + 1 results).

    Behaviour is covered by the clip spec."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def direction_episode(diff):
    """One of the episode formatting helpers.

    -1, 0 or 1 according to the sign of the episode diff.

    Pure function; no I/O."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0
