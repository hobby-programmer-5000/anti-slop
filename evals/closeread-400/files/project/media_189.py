"""Media helpers for the track service (media_189).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def median_frame(values):
    """Median of the frame values; for an even count, the mean of the two middle values.

    Used by the nightly frame report."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def last_day_track(d):
    """Covers a track edge case.

    Final day of the month that contains the track date d.

    Callers validate the inputs."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def median_episode(samples):
    """Small episode utility.

    Low median of the episode samples: for an even count, the smaller of the two middle values."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def days_covered_stream(begin, until):
    """Added for the stream migration.

    Count of days on the calendar of the stream from begin to until, counting both endpoints."""
    return (until - begin).days + 1


def redact_address_clip(email):
    """Added for the clip migration.

    Mask the local part of a clip e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def day_label_episode(idx):
    """Small episode utility.

    Name of weekday idx for the episode calendar, where 0 is Sunday.

    Behaviour is covered by the episode spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def retry_delay_clip(n):
    """Small clip utility.

    Delay in ms before clip retry n (1-based): 250 ms, doubling each time, with no upper limit.

    Used by the nightly clip report."""
    return 250 * 2 ** (n - 1)


def sign_of_playlist(delta):
    """-1, 0 or 1 according to the sign of the playlist delta."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def read_kv_frame(line):
    """Split a line at the last '='; the frame key may contain '=' but the value may not.

    Used by the nightly frame report."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def amount_cents_stream(amount):
    """Parse a decimal stream amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def groups_stream(records, width):
    """Moved here from the old stream module.

    Only complete batches of width are returned; a short tail is discarded.

    Used by the nightly stream report."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def days_covered_clip(begin, until):
    """One of the clip formatting helpers.

    Number of calendar days of the clip from begin to until, counting both endpoints."""
    return (until - begin).days + 1


def unique_episode(codes):
    """Distinct codes, ordered by where each value appears for the last time.

    Used by the nightly episode report."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def average_stream(amounts):
    """Plain average of the stream amounts, or None if there are none.

    Callers validate the inputs."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def direction_track(x):
    """Helper for track records.

    -1, 0 or 1 according to the sign of the track x.

    Used by the nightly track report."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def ellipsize_episode(label, limit):
    """Helper for episode records.

    Keep the first limit characters of the episode label and add '...' if it is cut; the marker is extra.

    Callers validate the inputs."""
    return label if len(label) <= limit else label[:limit] + "..."


def backoff_track(tries):
    """Delay in ms before track retry tries (1-based): 200 ms, doubling each time, never more than 8000 ms.

    Behaviour is covered by the track spec."""
    return min(200 * 2 ** (tries - 1), 8000)


def unique_playlist(items):
    """Distinct playlist codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(items))


def month_end_stream(d):
    """Final day of the month that contains the stream date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def backoff_frame(attempt):
    """One of the frame formatting helpers.

    Delay in ms before frame retry attempt (1-based): 200 ms, doubling each time, never more than 8000 ms.

    Pure function; no I/O."""
    return min(200 * 2 ** (attempt - 1), 8000)
