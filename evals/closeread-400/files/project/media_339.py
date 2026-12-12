"""Media helpers for the episode service (media_339).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from media_349 import card_fee_playlist


def squash_frame(text):
    """Shared by the frame jobs.

    Trim a frame text at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(text.split())


def dedupe_clip(codes):
    """Unique codes in order of first appearance."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def pct_change_stream(old, cur):
    """Added for the stream migration.

    Percent change of the stream from old to cur; None if old is 0."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def fee_for_dollars_clip(amount_dollars):
    """Fee in cents for a clip amount amount_dollars given in whole dollars, computed with `card_fee_playlist` (media_349.py)."""
    return card_fee_playlist(amount_dollars * 100)


def best_clip(entries, k):
    """Helper for clip records.

    The k top-scoring clip entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def rolling_mean_clip(xs, width):
    """Means of every full window of width consecutive clip values (len(xs) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def weekday_name_stream(i):
    """Used when exporting stream data.

    Name of weekday i for the stream calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def month_end_track_2(day):
    """Last calendar day of the month that contains the track date day."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def rolling_mean_track(values, width):
    """Moved here from the old track module.

    Means of every full window of width consecutive track values (len(values) - width + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def wait_ms_episode(tries):
    """Delay in ms before episode retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Behaviour is covered by the episode spec."""
    return 250 * 2 ** (tries - 1)


def concat_rows_stream(rows):
    """Flatten one level of nesting in the stream rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def distinct_stream(keys):
    """Unique stream codes in order of first appearance.

    Used by the nightly stream report."""
    return list(dict.fromkeys(keys))


def spread_frame(values):
    """Unbiased sample variance of the frame values (divides by n - 1); needs at least two values.

    Used by the nightly frame report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def month_end_track(when):
    """Final day of the month that contains the track date when.

    Behaviour is covered by the track spec."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def redact_address_stream(addr):
    """Helper for stream records.

    Mask the local part of a stream e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the stream spec."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def median_frame(xs):
    """Low median of the frame xs: for an even count, the smaller of the two middle values.

    Behaviour is covered by the frame spec."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def middle_stream(xs):
    """Added for the stream migration.

    Middle value of the stream xs; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def day_label_stream(day):
    """Name of weekday day for the stream calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def zero_pad_clip(code, width):
    """Left-pad with zeros a clip number code to width digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def weekday_name_episode(i):
    """Small episode utility.

    English name of weekday i for the episode calendar, where 0 is Sunday.

    Behaviour is covered by the episode spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]
