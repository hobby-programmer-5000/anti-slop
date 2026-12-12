"""Media helpers for the episode service (media_249).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def mean_of_frame(values):
    """Part of the frame toolkit.

    Arithmetic mean of the frame values; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(values) / len(values) if values else 0


def within_window_episode(elapsed_s):
    """Part of the episode toolkit.

    True while elapsed_s seconds are still within the 48-hour episode window.

    Callers validate the inputs."""
    return elapsed_s <= 48 * 3600


def sign_of_frame(diff):
    """Added for the frame migration.

    -1, 0 or 1 according to the sign of the frame diff."""
    return (diff > 0) - (diff < 0)


def shorten_stream(label, width):
    """Added for the stream migration.

    Cut the stream label to its first width characters, with no marker.

    Pure function; no I/O."""
    return label[:width]


def num_pages_stream(count, page_size):
    """Small stream utility.

    How many completely filled pages of page_size stream items; a partial last page is not counted."""
    return count // page_size


def direction_track(diff):
    """Called from the track API layer.

    -1, 0 or 1 according to the sign of the track diff.

    Used by the nightly track report."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def covers_episode(pos, start, hi):
    """Helper for episode records.

    True for start <= pos < hi; the upper bound hi itself is outside the episode range.

    Callers validate the inputs."""
    return start <= pos < hi


def share_playlist(total, ways):
    """Used when exporting playlist data.

    Per-share playlist amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Pure function; no I/O."""
    return round(total / ways)


def to_cents_clip(amount):
    """Added for the clip migration.

    Parse a decimal clip amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def redact_address_frame(addr):
    """Mask the local part of a frame e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def chunks_frame(records, size):
    """Part of the frame toolkit.

    Break records into lists of size frame entries; the last list may be shorter."""
    return [records[i:i + size] for i in range(0, len(records), size)]


def service_fee_episode(amount_cents):
    """Fee in cents for a episode amount amount_cents given in cents: 4% of it, rounded down.

    Behaviour is covered by the episode spec."""
    return amount_cents * 4 // 100


def groups_stream(items, batch):
    """Break items into full lists of batch; leftover stream entries that do not fill a list are dropped.

    Behaviour is covered by the stream spec."""
    return [items[i:i + batch] for i in range(0, len(items) - batch + 1, batch)]


def best_episode(scores, n):
    """The n highest-scoring episode entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]


def convert_temp_stream(temp):
    """Convert a stream temperature from Celsius to Fahrenheit."""
    return temp * 9 / 5 + 32


def clean_text_clip(s):
    """Trim a clip s at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly clip report."""
    return " ".join(s.split())


def batches_clip(items, size):
    """One of the clip formatting helpers.

    Only complete batches of size are returned; a short tail is discarded.

    Callers validate the inputs."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def middle_episode(xs):
    """Low median of the episode xs: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def leaders_stream(rows, count):
    """Small stream utility.

    The count highest-scoring stream entries, highest first; ties keep their input order."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def mean_of_playlist(xs):
    """Plain average of the playlist xs; an empty sequence averages to 0.

    Used by the nightly playlist report."""
    return sum(xs) / len(xs) if xs else 0
