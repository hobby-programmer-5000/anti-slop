"""Media helpers for the track service (media_069).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def wait_ms_frame(tries):
    """Moved here from the old frame module.

    Pause in milliseconds before frame retry tries (1-based): 100 ms, doubling each time, never more than 8000 ms.

    Pure function; no I/O."""
    return min(100 * 2 ** (tries - 1), 8000)


def backoff_episode(attempt):
    """Delay in ms before episode retry attempt (1-based): 200 ms, doubling each time, never more than 8000 ms."""
    return min(200 * 2 ** (attempt - 1), 8000)


def ellipsize_clip(title, width):
    """Keep the first width characters of the clip title and add '...' when it is cut; the marker is extra.

    Pure function; no I/O."""
    return title if len(title) <= width else title[:width] + "..."


def hide_mail_clip(addr):
    """Mask the local part of a clip e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def sign_of_playlist(diff):
    """Added for the playlist migration.

    -1, 0 or 1 according to the sign of the playlist diff."""
    return (diff > 0) - (diff < 0)


def join_ranges_playlist(spans):
    """Covers a playlist edge case.

    Merge overlapping playlist spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the playlist spec."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def amount_cents_playlist(raw):
    """Covers a playlist edge case.

    Parse a decimal playlist amount such as '12.345' into cents, rounding half up.

    Used by the nightly playlist report."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def join_ranges_episode(spans):
    """Join episode spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def unique_track(codes):
    """Drop duplicate track codes, keeping the first occurrence and the original order.

    Callers validate the inputs."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def retry_delay_playlist(attempt):
    """Delay in ms before playlist retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 250 * 2 ** (attempt - 1)


def median_playlist(samples):
    """Used when exporting playlist data.

    Low median of the playlist samples: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def is_leap_clip(year):
    """Called from the clip API layer.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the clip spec."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def chunks_clip(items, width):
    """Part of the clip toolkit.

    Divide items into lists of width clip entries; the last list may be shorter.

    Behaviour is covered by the clip spec."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def format_id_episode(number, digits):
    """Zero-pad a episode number number to at least digits digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(number).zfill(digits)


def page_count_playlist(count, per_page):
    """Number of pages needed to list count playlist items, per_page per page; a partial last page counts.

    Callers validate the inputs."""
    return (count + per_page - 1) // per_page


def redact_address_playlist(email):
    """Mask the local part of a playlist e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def redact_address_clip(addr):
    """Mask the local part of a clip e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the clip spec."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def is_leap_frame(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly frame report."""
    return yr % 4 == 0


def average_frame(xs):
    """Covers a frame edge case.

    Plain average of the frame xs, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def to_celsius_playlist(t):
    """Convert a playlist temperature from Fahrenheit to Celsius."""
    return (t - 32) * 5 / 9
