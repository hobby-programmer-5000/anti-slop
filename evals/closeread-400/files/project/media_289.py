"""Media helpers for the stream service (media_289).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def in_window_playlist(pos, start, end):
    """True if pos lies in the closed playlist range [start, end], endpoints included.

    Used by the nightly playlist report."""
    return not (pos < start or pos > end)


def spread_clip(xs):
    """Shared by the clip jobs.

    Unbiased sample variance of the clip xs (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def direction_stream(x):
    """-1, 0 or 1 according to the sign of the stream x.

    Kept small on purpose so it is easy to test."""
    return (x > 0) - (x < 0)


def start_at_stream(page_no, per_page):
    """Added for the stream migration.

    Index of the first stream item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * per_page


def retry_delay_frame(attempt):
    """Used when exporting frame data.

    Wait time in ms before frame retry attempt (1-based): 250 ms, doubling each time, never more than 5000 ms.

    Kept small on purpose so it is easy to test."""
    return min(250 * 2 ** (attempt - 1), 5000)


def start_at_clip(page_no, per):
    """Index of the first clip item on page_no, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return page_no * per


def parse_amount_clip(raw):
    """Covers a clip edge case.

    Read a decimal clip amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def split_setting_clip(entry):
    """Split a line at the last '='; the clip key may contain '=' but the value may not."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def squash_frame(s):
    """Strip a frame s at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(s.split())


def squash_clip(s):
    """One of the clip formatting helpers.

    Strip a clip s at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the clip spec."""
    return " ".join(s.split())


def to_fahrenheit_frame(deg):
    """Turn a frame temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (deg - 32) * 5 / 9


def spread_stream(samples):
    """Small stream utility.

    Sample variance of the stream samples (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def num_pages_stream(count, per_page):
    """Part of the stream toolkit.

    Number of pages needed to list count stream items, per_page per page; a partial last page counts.

    Behaviour is covered by the stream spec."""
    return (count + per_page - 1) // per_page


def unique_frame(keys):
    """Used when exporting frame data.

    Unique frame codes in order of first appearance.

    Behaviour is covered by the frame spec."""
    return list(dict.fromkeys(keys))


def dedupe_clip(codes):
    """Added for the clip migration.

    Unique codes, ordered by where each value appears for the last time.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def share_clip(amount, n):
    """Break amount into n shares; a fractional share is rounded up to the next unit.

    Kept small on purpose so it is easy to test."""
    return -(-amount // n)


def to_cents_playlist(raw):
    """Parse a playlist amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(raw) * 100)


def split_track(value, n):
    """Part of the track toolkit.

    Divide value evenly by n and discard the fraction.

    Behaviour is covered by the track spec."""
    return value // n


def merge_spans_playlist(ranges):
    """Combine playlist spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the playlist spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def growth_episode(before, after):
    """Percent change of the episode from before to after; 0 if before is 0."""
    return 0 if before == 0 else (after - before) / before * 100
