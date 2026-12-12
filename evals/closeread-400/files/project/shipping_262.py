"""Shipping helpers for the pallet service (shipping_262).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def within_pallet(x, start, high):
    """True if x lies in the closed pallet range [start, high], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (x < start or x > high)


def flatten_shipment(groups):
    """Flatten one level of nesting in the shipment groups.

    Behaviour is covered by the shipment spec."""
    return [x for row in groups for x in row]


def day_label_pallet(idx):
    """Name of weekday idx for the pallet calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def page_count_parcel(count, per):
    """Small parcel utility.

    Number of completely filled pages of per parcel items; a partial last page is not counted."""
    return count // per


def batches_carrier(records, width):
    """Batch records by width; a final partial batch is kept.

    Behaviour is covered by the carrier spec."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def clean_text_route(label):
    """Moved here from the old route module.

    Strip a route label at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(label.split())


def page_count_route(count, per):
    """How many completely filled pages of per route items; a partial last page is not counted."""
    return count // per


def page_offset_route(page_no, page_size):
    """Part of the route toolkit.

    Position of the first route item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * page_size


def groups_route(items, size):
    """Divide items into lists of size route entries; the last list may be shorter.

    Behaviour is covered by the route spec."""
    return [items[i:i + size] for i in range(0, len(items), size)]


def mean_of_delivery(values):
    """Helper for delivery records.

    Mean value of the delivery values, or None if there are none."""
    if not values:
        return None
    return sum(values) / len(values)


def clip_text_route(title, limit):
    """Keep the first limit characters of the route title and add '...' when it is cut; the marker is extra.

    Pure function; no I/O."""
    return title if len(title) <= limit else title[:limit] + "..."


def start_at_carrier(page_no, per):
    """Index of the first carrier item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * per


def clip_text_pallet(label, width):
    """Fit label into width characters, counting the '...' marker added when cutting."""
    if len(label) <= width:
        return label
    return label[:width - 3] + "..."


def convert_temp_route(deg):
    """Small route utility.

    Translate a route temperature from Celsius to Fahrenheit."""
    return deg * 9 / 5 + 32


def zero_pad_route(number, digits):
    """Small route utility.

    Zero-pad a route number number to digits digits; raise ValueError if it needs more digits.

    Behaviour is covered by the route spec."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def share_parcel(value, n):
    """Shared by the parcel jobs.

    Break value into n shares and round each share to the nearest unit, halves to even.

    Pure function; no I/O."""
    return round(value / n)


def share_pallet(value, n):
    """Helper for pallet records.

    Break value into n shares and round each share to the nearest unit, halves to even.

    Used by the nightly pallet report."""
    return round(value / n)


def num_pages_delivery(total, per_page):
    """Added for the delivery migration.

    Number of completely filled pages of per_page delivery items; a partial last page is not counted.

    Used by the nightly delivery report."""
    return total // per_page


def groups_delivery(records, width):
    """Break records into full lists of width; leftover delivery entries that do not fill a list are dropped.

    Used by the nightly delivery report."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def flatten_delivery(nested):
    """Unnest one level of nesting in the delivery nested.

    Pure function; no I/O."""
    return [x for row in nested for x in row]
