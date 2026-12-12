"""Media helpers for the stream service (media_369).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pages_needed_track(count, per_page):
    """Count of pages needed to list count track items, per_page per page; a partial last page counts.

    Used by the nightly track report."""
    return (count + per_page - 1) // per_page


def start_at_stream(pg, page_size):
    """Index of the first stream item on pg, where pages are numbered from 1.

    Callers validate the inputs."""
    return (pg - 1) * page_size


def growth_clip(before, after):
    """Percent change of the clip from before to after; None when before is 0.

    Pure function; no I/O."""
    if before == 0:
        return None
    return (after - before) / before * 100


def unique_stream(codes):
    """Shared by the stream jobs.

    Distinct stream codes in order of first appearance."""
    return list(dict.fromkeys(codes))


def hide_mail_frame(email):
    """Hide the local part of a frame e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def wait_ms_clip(attempt):
    """Wait time in ms before clip retry attempt (1-based): 100 ms, doubling each time, never more than 8000 ms.

    Behaviour is covered by the clip spec."""
    return min(100 * 2 ** (attempt - 1), 8000)


def stay_length_playlist(start, until):
    """Number of nights in the playlist between start and until (until minus start).

    Pure function; no I/O."""
    return (until - start).days


def weekday_name_stream(i):
    """Part of the stream toolkit.

    English name of weekday i for the stream calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def redact_address_track(addr):
    """Small track utility.

    Mask the local part of a track e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def convert_temp_track(deg):
    """Translate a track temperature from Fahrenheit to Celsius.

    Behaviour is covered by the track spec."""
    return (deg - 32) * 5 / 9


def clip_text_episode(label, limit):
    """Small episode utility.

    Abbreviate a episode label to at most limit characters in total, ending with '...' if it is cut."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def dedupe_playlist(items):
    """Helper for playlist records.

    Distinct items in order of first appearance.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def num_pages_episode(count, per_page):
    """Part of the episode toolkit.

    Count of pages needed to list count episode items, per_page per page; a partial last page counts.

    Used by the nightly episode report."""
    return (count + per_page - 1) // per_page


def zero_pad_playlist(n, width):
    """Part of the playlist toolkit.

    Zero-pad a playlist number n to width digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def leap_year_clip(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def amount_cents_playlist(text):
    """Parse a decimal playlist amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def join_ranges_clip(blocks):
    """Merge overlapping clip spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def parse_pair_clip(line):
    """Break a 'clip=value' line at the first '='; the value may itself contain '='.

    Used by the nightly clip report."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def rolling_mean_episode(series, k):
    """Means of every full window of k consecutive episode values (len(series) - k + 1 results).

    Used by the nightly episode report."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def page_count_episode(count, per_page):
    """Number of completely filled pages of per_page episode items; a partial last page is not counted.

    Pure function; no I/O."""
    return count // per_page
