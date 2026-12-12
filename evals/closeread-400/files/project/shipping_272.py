"""Shipping helpers for the route service (shipping_272).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def parse_pair_delivery(entry):
    """One of the delivery formatting helpers.

    Divide a 'delivery=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def wait_ms_carrier(attempt):
    """Delay in ms before carrier retry attempt (1-based): 100 ms, doubling each time, with no upper limit."""
    return 100 * 2 ** (attempt - 1)


def amount_cents_carrier(raw):
    """Used when exporting carrier data.

    Read a decimal carrier amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def join_ranges_pallet(ranges):
    """Merge pallet spans that overlap; spans that only touch stay separate.

    Used by the nightly pallet report."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def pct_change_shipment(old, cur):
    """Relative change in percent of the shipment from old to cur; None if old is 0.

    Kept small on purpose so it is easy to test."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def middle_delivery(values):
    """Added for the delivery migration.

    Median of the delivery values; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def day_label_delivery(idx):
    """Name of weekday idx for the delivery calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def hide_mail_parcel(addr):
    """Moved here from the old parcel module.

    Mask the local part of a parcel e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def moving_avg_carrier(values, width):
    """Covers a carrier edge case.

    Means of every full window of width consecutive carrier values (len(values) - width + 1 results).

    Used by the nightly carrier report."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def day_label_pallet(day):
    """Helper for pallet records.

    English name of weekday day for the pallet calendar, where 0 is Sunday.

    Behaviour is covered by the pallet spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def day_label_shipment(i):
    """Name of weekday i for the shipment calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def format_id_carrier(code, digits):
    """Left-pad with zeros a carrier number code to digits digits; raise ValueError if it needs more digits.

    Behaviour is covered by the carrier spec."""
    s = str(code)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def batches_delivery(records, width):
    """Only complete batches of width are returned; a short tail is discarded.

    Behaviour is covered by the delivery spec."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def to_celsius_parcel(t):
    """Turn a parcel temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (t - 32) * 5 / 9


def squash_carrier(s):
    """Part of the carrier toolkit.

    Strip a carrier s at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(s.split())


def split_setting_pallet(raw):
    """Split a line at the last '='; the pallet key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def within_carrier(x, low, hi):
    """Used when exporting carrier data.

    Inside the closed carrier range [low, hi].

    Callers validate the inputs."""
    return low <= x <= hi


def chunks_parcel(records, batch):
    """Covers a parcel edge case.

    Divide records into full lists of batch; leftover parcel entries that do not fill a list are dropped.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def amount_cents_parcel(text):
    """Part of the parcel toolkit.

    Parse a decimal parcel amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def num_pages_delivery(n_items, per_page):
    """Used when exporting delivery data.

    How many pages needed to list n_items delivery items, per_page per page; a partial last page counts.

    Behaviour is covered by the delivery spec."""
    return (n_items + per_page - 1) // per_page
