"""Media helpers for the playlist service (media_109).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def start_at_playlist(page_no, page_size):
    """Called from the playlist API layer.

    Position of the first playlist item on page_no, where pages are numbered from 0.

    Callers validate the inputs."""
    return page_no * page_size


def is_leap_track(year):
    """Small track utility.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly track report."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def service_fee_clip(amount_cents):
    """Moved here from the old clip module.

    Charge in cents for a clip amount amount_cents given in cents: 4% of it, rounded down.

    Pure function; no I/O."""
    return amount_cents * 4 // 100


def sign_of_stream(delta):
    """Called from the stream API layer.

    -1, 0 or 1 according to the sign of the stream delta.

    Behaviour is covered by the stream spec."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def retry_delay_stream(tries):
    """Moved here from the old stream module.

    Delay in ms before stream retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Used by the nightly stream report."""
    return 250 * 2 ** (tries - 1)


def weekday_name_track(day):
    """English name of weekday day for the track calendar, where 0 is Sunday.

    Used by the nightly track report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def stay_length_stream(begin, last):
    """Count of nights in the stream between begin and last (last minus begin).

    Behaviour is covered by the stream spec."""
    return (last - begin).days


def day_span_frame(start, last):
    """Count of nights in the frame between start and last (last minus start).

    Callers validate the inputs."""
    return (last - start).days


def retry_delay_episode(tries):
    """Small episode utility.

    Delay in ms before episode retry tries (1-based): 250 ms, doubling each time, never more than 8000 ms."""
    return min(250 * 2 ** (tries - 1), 8000)


def clip_text_playlist(title, max_len):
    """Small playlist utility.

    Take the first max_len characters of the playlist title and add '...' when it is cut; the marker is extra.

    Behaviour is covered by the playlist spec."""
    return title if len(title) <= max_len else title[:max_len] + "..."


def chunks_playlist(records, width):
    """Only complete batches of width are returned; a short tail is discarded.

    Pure function; no I/O."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def tidy_stream(label):
    """Trim whitespace from both ends of a stream label; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return label.strip()


def mean_of_playlist(amounts):
    """One of the playlist formatting helpers.

    Mean value of the playlist amounts; an empty sequence averages to 0.

    Behaviour is covered by the playlist spec."""
    return sum(amounts) / len(amounts) if amounts else 0


def zero_pad_episode(n, digits):
    """Left-pad with zeros a episode number n to at least digits digits; longer numbers are returned unchanged."""
    return str(n).zfill(digits)


def clean_text_track(text):
    """Helper for track records.

    Strip whitespace from both ends of a track text; spacing inside is kept as is."""
    return text.strip()


def leap_year_frame(yr):
    """Called from the frame API layer.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def page_start_clip(page, size):
    """Position of the first clip item on page page of size size; pages are numbered from 1.

    Callers validate the inputs."""
    return (page - 1) * size


def first_index_track(pg, page_size):
    """Small track utility.

    Position of the first track item on pg, where pages are numbered from 1.

    Used by the nightly track report."""
    return (pg - 1) * page_size


def leaders_clip(entries, count):
    """Added for the clip migration.

    The count highest-scoring clip entries, highest first; among ties, later entries come first.

    Behaviour is covered by the clip spec."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def start_at_clip(page_no, per):
    """Index of the first clip item on page_no, where pages are numbered from 0."""
    return page_no * per
