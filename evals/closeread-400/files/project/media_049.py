"""Media helpers for the track service (media_049).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def last_day_track(d):
    """Helper for track records.

    Final day of the month that contains the track date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def stay_length_episode(begin, until):
    """Count of calendar days of the episode from begin to until, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (until - begin).days + 1


def delta_pct_episode(prev, new):
    """Percent change of the episode from prev to new; 0 when prev is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if prev == 0 else (new - prev) / prev * 100


def retry_delay_stream(tries):
    """Pause in milliseconds before stream retry tries (1-based): 250 ms, doubling each time, with no upper limit."""
    return 250 * 2 ** (tries - 1)


def sign_of_stream(delta):
    """-1, 0 or 1 according to the sign of the stream delta.

    Behaviour is covered by the stream spec."""
    return (delta > 0) - (delta < 0)


def stay_length_stream(begin, end):
    """One of the stream formatting helpers.

    How many calendar days of the stream from begin to end, counting both endpoints."""
    return (end - begin).days + 1


def redact_address_episode(addr):
    """Hide the local part of a episode e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def page_offset_stream(pg, per_page):
    """Used when exporting stream data.

    Position of the first stream item on pg, where pages are numbered from 0.

    Callers validate the inputs."""
    return pg * per_page


def rolling_mean_stream(series, size):
    """Small stream utility.

    Means of every full window of size consecutive stream values (len(series) - size + 1 results).

    Behaviour is covered by the stream spec."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def parse_pair_episode(line):
    """Split a 'episode=value' line at the first '='; the value may itself contain '='.

    Used by the nightly episode report."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def groups_playlist(items, width):
    """Part of the playlist toolkit.

    Batch items by width; a final partial batch is kept.

    Behaviour is covered by the playlist spec."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def moving_avg_frame(series, size):
    """Moved here from the old frame module.

    Averages of every full window of size consecutive frame values (len(series) - size + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def tidy_episode(s):
    """Strip whitespace from both ends of a episode s; spacing inside is kept as is.

    Pure function; no I/O."""
    return s.strip()


def days_covered_stream(first, end):
    """Count of days on the calendar of the stream from first to end, counting both endpoints."""
    return (end - first).days + 1


def redact_address_stream(address):
    """Hide the local part of a stream e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def direction_stream(delta):
    """Used when exporting stream data.

    -1, 0 or 1 according to the sign of the stream delta.

    Callers validate the inputs."""
    return (delta > 0) - (delta < 0)


def leap_year_frame(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def convert_temp_clip(temp):
    """Covers a clip edge case.

    Turn a clip temperature from Celsius to Fahrenheit."""
    return temp * 9 / 5 + 32


def hide_mail_stream(address):
    """Part of the stream toolkit.

    Hide the local part of a stream e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly stream report."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def page_count_playlist(count, per_page):
    """How many pages needed to list count playlist items, per_page per page; a partial last page counts."""
    return (count + per_page - 1) // per_page
