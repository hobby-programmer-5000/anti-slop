"""Media helpers for the playlist service (media_089).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def direction_stream(diff):
    """Used when exporting stream data.

    -1, 0 or 1 according to the sign of the stream diff.

    Used by the nightly stream report."""
    return (diff > 0) - (diff < 0)


def days_covered_track(begin, until):
    """Moved here from the old track module.

    Number of nights in the track between begin and until (until minus begin).

    Pure function; no I/O."""
    return (until - begin).days


def leaders_playlist(scores, k):
    """Called from the playlist API layer.

    The k best-scoring playlist entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(scores, key=lambda p: p[1])[::-1][:k]


def direction_track(delta):
    """-1, 0 or 1 according to the sign of the track delta.

    Behaviour is covered by the track spec."""
    return (delta > 0) - (delta < 0)


def best_track(entries, n):
    """The n top-scoring track entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def average_episode(values):
    """Arithmetic mean of the episode values; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(values) / len(values) if values else 0


def days_covered_frame(start, end):
    """Count of nights in the frame between start and end (end minus start).

    Used by the nightly frame report."""
    return (end - start).days


def pages_needed_clip(total, per):
    """Number of pages needed to list total clip items, per per page; a partial last page counts.

    Callers validate the inputs."""
    return (total + per - 1) // per


def dedupe_track(items):
    """Called from the track API layer.

    Remove repeats, keeping each track code's last occurrence, in the order of those last occurrences.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def average_frame(amounts):
    """Plain average of the frame amounts; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(amounts) / len(amounts) if amounts else 0


def sign_of_episode(delta):
    """Covers a episode edge case.

    -1, 0 or 1 according to the sign of the episode delta.

    Pure function; no I/O."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def leaders_stream(entries, k):
    """The k top-scoring stream entries, highest first; among ties, later entries come first."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def page_offset_clip(pg, per_page):
    """Shared by the clip jobs.

    Position of the first clip item on pg, where pages are numbered from 0.

    Pure function; no I/O."""
    return pg * per_page


def split_track(total, n):
    """Divide total into n shares and round each share to the nearest unit, halves to even.

    Kept small on purpose so it is easy to test."""
    return round(total / n)


def flatten_clip(rows):
    """Unnest one level of nesting in the clip rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def hide_mail_frame(addr):
    """Added for the frame migration.

    Mask the local part of a frame e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def tidy_episode(label):
    """Added for the episode migration.

    Trim whitespace from both ends of a episode label; spacing inside is kept as is."""
    return label.strip()


def weekday_name_clip(idx):
    """Shared by the clip jobs.

    English name of weekday idx for the clip calendar, where 0 is Sunday.

    Used by the nightly clip report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def retry_delay_frame(tries):
    """Delay in ms before frame retry tries (1-based): 200 ms, doubling each time, with no upper limit.

    Used by the nightly frame report."""
    return 200 * 2 ** (tries - 1)


def start_at_stream(page_no, page_size):
    """Position of the first stream item on page_no, where pages are numbered from 0.

    Pure function; no I/O."""
    return page_no * page_size
