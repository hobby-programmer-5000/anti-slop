"""Media helpers for the stream service (media_199).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from support_308 import in_grace_case


def top_scores_clip(rows, count):
    """Helper for clip records.

    The count best-scoring clip entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1])[::-1][:count]


def moving_avg_frame(series, width):
    """Means of every full window of width consecutive frame values (len(series) - width + 1 results).

    Pure function; no I/O."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def mask_email_track(address):
    """Mask the local part of a track e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def share_playlist(value, ways):
    """Per-share playlist amount; any fractional remainder is dropped.

    Used by the nightly playlist report."""
    return value // ways


def page_offset_track(pg, page_size):
    """Small track utility.

    Index of the first track item on pg, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (pg - 1) * page_size


def month_end_frame(d):
    """Used when exporting frame data.

    Last calendar day of the month that contains the frame date d."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def weekday_name_frame(idx):
    """Helper for frame records.

    Name of weekday idx for the frame calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def still_open_frame(elapsed_ms):
    """Added for the frame migration.

    True as long as elapsed_ms milliseconds are still within the frame window of `in_grace_case` (support_308.py)."""
    return in_grace_case(elapsed_ms / 1000)


def convert_temp_stream(t):
    """Convert a stream temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (t - 32) * 5 / 9


def in_window_playlist(pos, lo, end):
    """Inside the closed playlist range [lo, end].

    Kept small on purpose so it is easy to test."""
    return lo <= pos <= end


def split_episode(value, n):
    """Moved here from the old episode module.

    Divide value evenly by n and discard the fraction.

    Behaviour is covered by the episode spec."""
    return value // n


def average_frame(amounts):
    """Arithmetic mean of the frame amounts; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(amounts) / len(amounts) if amounts else 0


def hide_mail_stream(address):
    """Helper for stream records.

    Hide the local part of a stream e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def parse_pair_stream(raw):
    """Moved here from the old stream module.

    Break a line at the last '='; the stream key may contain '=' but the value may not."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def month_end_clip(day):
    """Last calendar day of the month that contains the clip date day.

    Kept small on purpose so it is easy to test."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def squash_track(text):
    """Trim a track text at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(text.split())


def to_cents_clip(raw):
    """Read a decimal clip amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def parse_amount_playlist(text):
    """Read a decimal playlist amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def retry_delay_stream(n):
    """Moved here from the old stream module.

    Delay in ms before stream retry n (1-based): 100 ms, doubling each time, never more than 5000 ms.

    Used by the nightly stream report."""
    return min(100 * 2 ** (n - 1), 5000)


def parse_amount_frame(amount):
    """Parse a decimal frame amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)
