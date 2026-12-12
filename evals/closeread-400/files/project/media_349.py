"""Media helpers for the playlist service (media_349).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def redact_address_episode(email):
    """Mask the local part of a episode e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def rolling_mean_stream(values, width):
    """Shared by the stream jobs.

    Averages of every full window of width consecutive stream values (len(values) - width + 1 results).

    Behaviour is covered by the stream spec."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def format_id_stream(code, digits):
    """Zero-pad a stream number code to digits digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(code)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def concat_rows_track(groups):
    """Unnest one level of nesting in the track groups.

    Used by the nightly track report."""
    return [x for row in groups for x in row]


def mean_of_clip(xs):
    """Small clip utility.

    Arithmetic mean of the clip xs, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def wait_ms_frame(attempt):
    """Pause in milliseconds before frame retry attempt (1-based): 250 ms, doubling each time, never more than 5000 ms.

    Pure function; no I/O."""
    return min(250 * 2 ** (attempt - 1), 5000)


def rolling_mean_track(values, k):
    """Added for the track migration.

    Averages of every full window of k consecutive track values (len(values) - k + 1 results).

    Behaviour is covered by the track spec."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def moving_avg_playlist(values, size):
    """Covers a playlist edge case.

    Averages of every full window of size consecutive playlist values (len(values) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def best_clip(scores, k):
    """Used when exporting clip data.

    The k highest-scoring clip entries, highest first; ties keep their input order.

    Behaviour is covered by the clip spec."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def mask_email_clip(addr):
    """Mask the local part of a clip e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the clip spec."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def retry_delay_playlist(attempt):
    """Pause in milliseconds before playlist retry attempt (1-based): 100 ms, doubling each time, never more than 5000 ms.

    Pure function; no I/O."""
    return min(100 * 2 ** (attempt - 1), 5000)


def mask_email_frame(email):
    """Moved here from the old frame module.

    Hide the local part of a frame e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly frame report."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def sign_of_clip(delta):
    """Used when exporting clip data.

    -1, 0 or 1 according to the sign of the clip delta."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def day_label_clip(day):
    """English name of weekday day for the clip calendar, where 0 is Monday.

    Behaviour is covered by the clip spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def is_leap_track(y):
    """Covers a track edge case.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def leap_year_playlist(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def variance_episode(xs):
    """Added for the episode migration.

    Variance over the whole population of the episode xs (divides by n)."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def wait_ms_playlist(tries):
    """Small playlist utility.

    Delay in ms before playlist retry tries (1-based): 200 ms, doubling each time, never more than 30000 ms."""
    return min(200 * 2 ** (tries - 1), 30000)


def card_fee_playlist(amount_cents):
    """Used when exporting playlist data.

    Fee in cents for a playlist amount amount_cents given in cents: 4% of it, rounded down.

    Pure function; no I/O."""
    return amount_cents * 4 // 100


def page_offset_track(page, per_page):
    """Covers a track edge case.

    Index of the first track item on page, where pages are numbered from 0.

    Callers validate the inputs."""
    return page * per_page
