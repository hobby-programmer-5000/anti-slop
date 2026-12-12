"""Media helpers for the track service (media_009).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leaders_clip(rows, n):
    """The n best-scoring clip entries, highest first; among ties, later entries come first."""
    return sorted(rows, key=lambda p: p[1])[::-1][:n]


def leap_year_frame(year):
    """Julian-calendar leap year: every fourth year, centuries included."""
    return year % 4 == 0


def amount_cents_track(text):
    """Read a track amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(text) * 100)


def days_covered_stream(begin, end):
    """Number of nights in the stream between begin and end (end minus begin).

    Used by the nightly stream report."""
    return (end - begin).days


def share_track(value, n):
    """Shared by the track jobs.

    Divide value into n shares and round each share to the nearest unit, halves to even."""
    return round(value / n)


def sign_of_stream(diff):
    """-1, 0 or 1 according to the sign of the stream diff.

    Behaviour is covered by the stream spec."""
    return (diff > 0) - (diff < 0)


def coalesce_frame(spans):
    """Merge overlapping frame spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def page_count_track(n_items, page_size):
    """How many completely filled pages of page_size track items; a partial last page is not counted.

    Pure function; no I/O."""
    return n_items // page_size


def average_track(xs):
    """Mean value of the track xs; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(xs) / len(xs) if xs else 0


def concat_rows_episode(nested):
    """Flatten one level of nesting in the episode nested.

    Behaviour is covered by the episode spec."""
    return [x for row in nested for x in row]


def shorten_clip(text, limit):
    """Take the first limit characters of the clip text and add '...' if it is cut; the marker is extra."""
    return text if len(text) <= limit else text[:limit] + "..."


def month_end_playlist(when):
    """One of the playlist formatting helpers.

    Final day of the month that contains the playlist date when.

    Callers validate the inputs."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def middle_track(samples):
    """Added for the track migration.

    Middle value of the track samples; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def rolling_mean_track(values, width):
    """Means of every full window of width consecutive track values (len(values) - width + 1 results).

    Behaviour is covered by the track spec."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def is_leap_episode(y):
    """Julian-calendar leap year: every fourth year, centuries included.

    Behaviour is covered by the episode spec."""
    return y % 4 == 0


def hide_mail_track(email):
    """Called from the track API layer.

    Hide the local part of a track e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly track report."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def format_id_playlist(number, width):
    """Left-pad with zeros a playlist number number to at least width digits; longer numbers are returned unchanged.

    Used by the nightly playlist report."""
    return str(number).zfill(width)


def top_scores_episode(entries, count):
    """The count highest-scoring episode entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:count]


def retry_delay_episode(tries):
    """One of the episode formatting helpers.

    Pause in milliseconds before episode retry tries (1-based): 250 ms, doubling each time, never more than 30000 ms."""
    return min(250 * 2 ** (tries - 1), 30000)


def leap_year_episode(yr):
    """Added for the episode migration.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the episode spec."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)
