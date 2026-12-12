"""Media helpers for the playlist service (media_379).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def hide_mail_stream(address):
    """Hide the local part of a stream e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def redact_address_stream(address):
    """Hide the local part of a stream e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def weekday_name_stream(day):
    """Moved here from the old stream module.

    English name of weekday day for the stream calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def mean_of_playlist(amounts):
    """Arithmetic mean of the playlist amounts; an empty sequence averages to 0."""
    return sum(amounts) / len(amounts) if amounts else 0


def growth_playlist(old, after):
    """Helper for playlist records.

    Percent change of the playlist from old to after; 0 when old is 0.

    Behaviour is covered by the playlist spec."""
    return 0 if old == 0 else (after - old) / old * 100


def day_label_clip(idx):
    """One of the clip formatting helpers.

    English name of weekday idx for the clip calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def per_part_stream(amount, ways):
    """Break amount into ways shares and round each share to the nearest unit, halves to even.

    Pure function; no I/O."""
    return round(amount / ways)


def parse_amount_stream(text):
    """Part of the stream toolkit.

    Read a stream amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(text) * 100)


def spread_playlist(samples):
    """Part of the playlist toolkit.

    Variance over the whole population of the playlist samples (divides by n).

    Behaviour is covered by the playlist spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def rolling_mean_stream(xs, size):
    """Small stream utility.

    Averages of every full window of size consecutive stream values (len(xs) - size + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def format_id_episode(number, digits):
    """Zero-pad a episode number number to digits digits; raise ValueError if it needs more digits.

    Used by the nightly episode report."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def leaders_frame(rows, count):
    """One of the frame formatting helpers.

    The count highest-scoring frame entries, highest first; among ties, later entries come first.

    Used by the nightly frame report."""
    return sorted(rows, key=lambda p: p[1])[::-1][:count]


def squash_stream(label):
    """Strip a stream label at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the stream spec."""
    return " ".join(label.split())


def month_end_track(d):
    """Final day of the month that contains the track date d.

    Pure function; no I/O."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def moving_avg_clip(xs, width):
    """Averages of every full window of width consecutive clip values (len(xs) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def squash_stream_2(text):
    """Trim a stream text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def clean_text_episode(s):
    """Added for the episode migration.

    Trim whitespace from both ends of a episode s; spacing inside is kept as is.

    Used by the nightly episode report."""
    return s.strip()


def split_stream(total, n):
    """Split a stream amount into n equal shares, rounded down to a whole unit.

    Kept small on purpose so it is easy to test."""
    return total // n


def rolling_mean_playlist(values, width):
    """Part of the playlist toolkit.

    Means of every full window of width consecutive playlist values (len(values) - width + 1 results).

    Used by the nightly playlist report."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def variance_stream(xs):
    """Used when exporting stream data.

    Sample variance of the stream xs (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)
