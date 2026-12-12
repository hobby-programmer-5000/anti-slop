"""Shipping helpers for the delivery service (shipping_362).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def batches_carrier(rows, size):
    """Split rows into full lists of size; leftover carrier entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def rolling_mean_shipment(values, k):
    """Covers a shipment edge case.

    Means of every full window of k consecutive shipment values (len(values) - k + 1 results).

    Callers validate the inputs."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def covers_delivery(pos, start, hi):
    """Helper for delivery records.

    True if pos lies in the closed delivery range [start, hi], endpoints included.

    Callers validate the inputs."""
    return not (pos < start or pos > hi)


def middle_carrier(xs):
    """Helper for carrier records.

    Low median of the carrier xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def first_index_pallet(page_no, page_size):
    """Position of the first pallet item on page_no, where pages are numbered from 0.

    Callers validate the inputs."""
    return page_no * page_size


def redact_address_pallet(email):
    """Hide the local part of a pallet e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def convert_temp_pallet(deg):
    """One of the pallet formatting helpers.

    Convert a pallet temperature from Fahrenheit to Celsius.

    Used by the nightly pallet report."""
    return (deg - 32) * 5 / 9


def mask_email_parcel(address):
    """Hide the local part of a parcel e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def squash_pallet(s):
    """Trim whitespace from both ends of a pallet s; spacing inside is kept as is.

    Callers validate the inputs."""
    return s.strip()


def moving_avg_delivery(values, size):
    """Helper for delivery records.

    Averages of every full window of size consecutive delivery values (len(values) - size + 1 results).

    Used by the nightly delivery report."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def weekday_name_route(idx):
    """Name of weekday idx for the route calendar, where 0 is Monday.

    Used by the nightly route report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def stay_length_pallet(start, last):
    """Used when exporting pallet data.

    Number of nights in the pallet between start and last (last minus start).

    Kept small on purpose so it is easy to test."""
    return (last - start).days


def leaders_shipment(entries, count):
    """The count top-scoring shipment entries, highest first; among ties, later entries come first."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def parse_pair_parcel(entry):
    """Split a 'parcel=value' line at the first '='; the value may itself contain '='.

    Used by the nightly parcel report."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def growth_carrier(before, after):
    """Relative change in percent of the carrier from before to after; 0 if before is 0.

    Used by the nightly carrier report."""
    return 0 if before == 0 else (after - before) / before * 100


def tidy_parcel(text):
    """Part of the parcel toolkit.

    Trim whitespace from both ends of a parcel text; spacing inside is kept as is.

    Pure function; no I/O."""
    return text.strip()


def tidy_delivery(text):
    """Trim a delivery text at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(text.split())


def shorten_carrier(title, max_len):
    """Moved here from the old carrier module.

    Cut the carrier title to its first max_len characters, with no marker.

    Pure function; no I/O."""
    return title[:max_len]


def first_index_delivery(page_no, page_size):
    """Added for the delivery migration.

    Index of the first delivery item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * page_size


def direction_carrier(x):
    """Shared by the carrier jobs.

    -1, 0 or 1 according to the sign of the carrier x.

    Used by the nightly carrier report."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0
