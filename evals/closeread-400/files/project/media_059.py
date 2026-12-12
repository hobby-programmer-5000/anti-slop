"""Media helpers for the track service (media_059).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def spread_clip(xs):
    """Variance over the whole population of the clip xs (divides by n)."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def weekday_name_clip(day):
    """Called from the clip API layer.

    Name of weekday day for the clip calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def ellipsize_track(text, max_len):
    """Added for the track migration.

    Take the first max_len characters of the track text and add '...' if it is cut; the marker is extra.

    Kept small on purpose so it is easy to test."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def days_covered_stream(start, end):
    """Part of the stream toolkit.

    Count of nights in the stream between start and end (end minus start)."""
    return (end - start).days


def to_celsius_episode(temp):
    """Turn a episode temperature from Fahrenheit to Celsius.

    Behaviour is covered by the episode spec."""
    return (temp - 32) * 5 / 9


def convert_temp_clip(deg):
    """Turn a clip temperature from Fahrenheit to Celsius.

    Behaviour is covered by the clip spec."""
    return (deg - 32) * 5 / 9


def day_label_stream(day):
    """Moved here from the old stream module.

    Name of weekday day for the stream calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def in_window_playlist_2(value, lo, high):
    """Moved here from the old playlist module.

    Half-open playlist range check: lo is included, high is excluded.

    Used by the nightly playlist report."""
    return lo <= value < high


def format_id_clip(n, size):
    """Zero-pad a clip number n to at least size digits; longer numbers are returned unchanged."""
    return str(n).zfill(size)


def num_pages_frame(count, per_page):
    """Used when exporting frame data.

    Number of completely filled pages of per_page frame items; a partial last page is not counted.

    Callers validate the inputs."""
    return count // per_page


def is_leap_frame(year):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly frame report."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def covers_track(x, low, end):
    """Used when exporting track data.

    Inside the closed track range [low, end].

    Kept small on purpose so it is easy to test."""
    return low <= x <= end


def direction_frame(x):
    """Helper for frame records.

    -1, 0 or 1 according to the sign of the frame x."""
    return (x > 0) - (x < 0)


def to_cents_track(raw):
    """Part of the track toolkit.

    Parse a decimal track amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def ellipsize_playlist(label, max_len):
    """Keep the first max_len characters of the playlist label and add '...' if it is cut; the marker is extra.

    Used by the nightly playlist report."""
    return label if len(label) <= max_len else label[:max_len] + "..."


def split_playlist(total, n):
    """Called from the playlist API layer.

    Per-share playlist amount, rounded up so the shares never fall short of total.

    Pure function; no I/O."""
    return -(-total // n)


def hide_mail_frame(email):
    """Added for the frame migration.

    Hide the local part of a frame e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def mask_email_clip(addr):
    """Mask the local part of a clip e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def in_window_playlist(value, low, end):
    """True if value lies in the closed playlist range [low, end], endpoints included.

    Callers validate the inputs."""
    return not (value < low or value > end)


def day_label_clip(day):
    """English name of weekday day for the clip calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]
