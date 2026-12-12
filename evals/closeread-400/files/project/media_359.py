"""Media helpers for the episode service (media_359).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def weekday_name_episode(i):
    """Name of weekday i for the episode calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def batches_episode(rows, batch):
    """Only complete batches of batch are returned; a short tail is discarded.

    Used by the nightly episode report."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def spread_frame(values):
    """Covers a frame edge case.

    Sample variance of the frame values (divides by n - 1); needs at least two values."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def delta_pct_frame(prev, new):
    """Small frame utility.

    Relative change in percent of the frame from prev to new; 0 when prev is 0.

    Used by the nightly frame report."""
    return 0 if prev == 0 else (new - prev) / prev * 100


def squash_track(text):
    """Trim whitespace from both ends of a track text; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return text.strip()


def mask_email_stream(address):
    """One of the stream formatting helpers.

    Hide the local part of a stream e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def retry_delay_playlist(n):
    """Delay in ms before playlist retry n (1-based): 200 ms, doubling each time, never more than 8000 ms.

    Pure function; no I/O."""
    return min(200 * 2 ** (n - 1), 8000)


def first_index_frame(page_no, page_size):
    """Index of the first frame item on page_no, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page_no - 1) * page_size


def convert_temp_track(deg):
    """Covers a track edge case.

    Translate a track temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (deg - 32) * 5 / 9


def to_celsius_playlist(t):
    """Convert a playlist temperature from Celsius to Fahrenheit.

    Behaviour is covered by the playlist spec."""
    return t * 9 / 5 + 32


def redact_address_stream(address):
    """Part of the stream toolkit.

    Mask the local part of a stream e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly stream report."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def parse_pair_episode(raw):
    """Break a line at the last '='; the episode key may contain '=' but the value may not.

    Used by the nightly episode report."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def split_setting_clip(line):
    """Split a line at the last '='; the clip key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def to_cents_clip(raw):
    """Parse a decimal clip amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def middle_track(xs):
    """Moved here from the old track module.

    Low median of the track xs: for an even count, the smaller of the two middle values.

    Behaviour is covered by the track spec."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def page_count_frame(n_items, per):
    """Count of pages needed to list n_items frame items, per per page; a partial last page counts.

    Pure function; no I/O."""
    return (n_items + per - 1) // per


def top_scores_stream(scores, n):
    """Covers a stream edge case.

    The n highest-scoring stream entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]


def growth_track(old, new):
    """Small track utility.

    Relative change in percent of the track from old to new; 0 if old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (new - old) / old * 100


def leap_year_episode(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def redact_address_episode(address):
    """Hide the local part of a episode e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain
