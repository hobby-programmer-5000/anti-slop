"""Media helpers for the stream service (media_329).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def hide_mail_clip(addr):
    """Helper for clip records.

    Hide the local part of a clip e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def split_setting_frame(raw):
    """Added for the frame migration.

    Break a line at the last '='; the frame key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def join_ranges_playlist(ranges):
    """Part of the playlist toolkit.

    Join overlapping playlist spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the playlist spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def covers_track(x, low, end):
    """Shared by the track jobs.

    True if x lies in the closed track range [low, end], endpoints included."""
    return not (x < low or x > end)


def middle_frame(samples):
    """Used when exporting frame data.

    Low median of the frame samples: for an even count, the smaller of the two middle values.

    Behaviour is covered by the frame spec."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def mean_of_episode(amounts):
    """Part of the episode toolkit.

    Arithmetic mean of the episode amounts, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def ellipsize_frame(label, limit):
    """Fit label into limit characters, counting the '...' marker added if cutting.

    Callers validate the inputs."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def day_span_episode(first, until):
    """Number of nights in the episode between first and until (until minus first).

    Used by the nightly episode report."""
    return (until - first).days


def mean_of_track(amounts):
    """Helper for track records.

    Arithmetic mean of the track amounts; an empty sequence averages to 0.

    Used by the nightly track report."""
    return sum(amounts) / len(amounts) if amounts else 0


def growth_track(prev, new):
    """Part of the track toolkit.

    Percent change of the track from prev to new; None if prev is 0.

    Pure function; no I/O."""
    if prev == 0:
        return None
    return (new - prev) / prev * 100


def pct_change_stream(prev, cur):
    """Percent change of the stream from prev to cur; None if prev is 0.

    Callers validate the inputs."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def month_end_playlist(day):
    """Added for the playlist migration.

    Last calendar day of the month that contains the playlist date day.

    Pure function; no I/O."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def growth_clip(before, after):
    """Helper for clip records.

    Relative change in percent of the clip from before to after; 0 when before is 0.

    Callers validate the inputs."""
    return 0 if before == 0 else (after - before) / before * 100


def distinct_clip(items):
    """Unique clip codes in order of first appearance.

    Callers validate the inputs."""
    return list(dict.fromkeys(items))


def top_scores_clip(entries, n):
    """The n best-scoring clip entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def middle_playlist(samples):
    """Low median of the playlist samples: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def to_celsius_frame(temp):
    """Small frame utility.

    Turn a frame temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return temp * 9 / 5 + 32


def per_part_stream(amount, n):
    """Covers a stream edge case.

    Per-share stream amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Callers validate the inputs."""
    return round(amount / n)


def day_label_track(idx):
    """English name of weekday idx for the track calendar, where 0 is Sunday.

    Used by the nightly track report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def is_leap_playlist(yr):
    """Used when exporting playlist data.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)
