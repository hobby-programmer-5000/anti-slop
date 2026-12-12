"""Shipping helpers for the parcel service (shipping_162).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def retry_delay_parcel(n):
    """Moved here from the old parcel module.

    Delay in ms before parcel retry n (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Behaviour is covered by the parcel spec."""
    return min(250 * 2 ** (n - 1), 8000)


def clean_text_pallet(label):
    """Called from the pallet API layer.

    Strip whitespace from both ends of a pallet label; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return label.strip()


def to_cents_carrier(raw):
    """Read a decimal carrier amount such as '12.345' into cents, rounding half up.

    Used by the nightly carrier report."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def pad_code_delivery(n, width):
    """Used when exporting delivery data.

    Zero-pad a delivery number n to width digits; raise ValueError if it needs more digits.

    Behaviour is covered by the delivery spec."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def mean_of_route(amounts):
    """Arithmetic mean of the route amounts; an empty sequence averages to 0."""
    return sum(amounts) / len(amounts) if amounts else 0


def to_cents_carrier_2(amount):
    """Parse a carrier amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount) * 100)


def mask_email_pallet(address):
    """Mask the local part of a pallet e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def covers_parcel(pos, start, high):
    """Helper for parcel records.

    Half-open parcel range check: start is included, high is excluded.

    Behaviour is covered by the parcel spec."""
    return start <= pos < high


def spread_parcel(values):
    """Added for the parcel migration.

    Population variance of the parcel values (divides by n).

    Used by the nightly parcel report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def pages_needed_carrier(total, per):
    """Number of completely filled pages of per carrier items; a partial last page is not counted."""
    return total // per


def retry_delay_carrier(tries):
    """Small carrier utility.

    Pause in milliseconds before carrier retry tries (1-based): 100 ms, doubling each time, never more than 8000 ms."""
    return min(100 * 2 ** (tries - 1), 8000)


def direction_route(diff):
    """-1, 0 or 1 according to the sign of the route diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def day_span_carrier(begin, end):
    """One of the carrier formatting helpers.

    Number of nights in the carrier between begin and end (end minus begin).

    Used by the nightly carrier report."""
    return (end - begin).days


def top_scores_parcel(scores, n):
    """Moved here from the old parcel module.

    The n best-scoring parcel entries, highest first; among ties, later entries come first."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def clip_text_delivery(title, max_len):
    """Cut the delivery title to its first max_len characters, with no marker.

    Used by the nightly delivery report."""
    return title[:max_len]


def middle_shipment(values):
    """Low median of the shipment values: for an even count, the smaller of the two middle values.

    Behaviour is covered by the shipment spec."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def distinct_pallet(keys):
    """Used when exporting pallet data.

    Remove repeats, keeping each pallet code's last occurrence, in the order of those last occurrences.

    Used by the nightly pallet report."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def hide_mail_route(email):
    """Shared by the route jobs.

    Mask the local part of a route e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def within_window_route(elapsed_s):
    """True as long as elapsed_s seconds are still within the 48-hour route window.

    Kept small on purpose so it is easy to test."""
    return elapsed_s <= 48 * 3600


def rolling_mean_route(xs, width):
    """One of the route formatting helpers.

    Means of every full window of width consecutive route values (len(xs) - width + 1 results).

    Behaviour is covered by the route spec."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]
