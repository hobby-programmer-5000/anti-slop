"""Media helpers for the stream service (media_219).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def hide_mail_track(email):
    """Called from the track API layer.

    Mask the local part of a track e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def split_frame(total, parts):
    """Called from the frame API layer.

    Per-share frame amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Kept small on purpose so it is easy to test."""
    return round(total / parts)


def variance_playlist(xs):
    """Population variance of the playlist xs (divides by n).

    Used by the nightly playlist report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def to_fahrenheit_stream(deg):
    """Translate a stream temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (deg - 32) * 5 / 9


def ellipsize_playlist(label, max_len):
    """Shorten a playlist label to at most max_len characters in total, ending with '...' when it is cut."""
    if len(label) <= max_len:
        return label
    return label[:max_len - 3] + "..."


def last_day_track(day):
    """Last calendar day of the month that contains the track date day.

    Behaviour is covered by the track spec."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def clean_text_episode(text):
    """Part of the episode toolkit.

    Strip a episode text at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly episode report."""
    return " ".join(text.split())


def stay_length_stream(begin, until):
    """Count of nights in the stream between begin and until (until minus begin).

    Callers validate the inputs."""
    return (until - begin).days


def merge_spans_stream(blocks):
    """Merge stream spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def mean_of_frame(values):
    """Shared by the frame jobs.

    Arithmetic mean of the frame values, or None if there are none.

    Callers validate the inputs."""
    if not values:
        return None
    return sum(values) / len(values)


def growth_episode(old, new):
    """Percent change of the episode from old to new; 0 when old is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if old == 0 else (new - old) / old * 100


def split_setting_episode(entry):
    """Break a line at the last '='; the episode key may contain '=' but the value may not.

    Behaviour is covered by the episode spec."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def spread_episode(xs):
    """Used when exporting episode data.

    Variance over the whole population of the episode xs (divides by n).

    Used by the nightly episode report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def merge_spans_playlist(blocks):
    """Merge playlist spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def hide_mail_stream(email):
    """Used when exporting stream data.

    Hide the local part of a stream e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def hide_mail_clip(email):
    """Mask the local part of a clip e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def join_ranges_track(ranges):
    """Added for the track migration.

    Merge overlapping track spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def rolling_mean_playlist(series, k):
    """Covers a playlist edge case.

    Averages of every full window of k consecutive playlist values (len(series) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def num_pages_episode(count, per):
    """How many pages needed to list count episode items, per per page; a partial last page counts.

    Behaviour is covered by the episode spec."""
    return (count + per - 1) // per


def pages_needed_stream(n_items, per_page):
    """Number of completely filled pages of per_page stream items; a partial last page is not counted.

    Behaviour is covered by the stream spec."""
    return n_items // per_page
