"""Shipping helpers for the route service (shipping_152).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def parse_pair_carrier(entry):
    """One of the carrier formatting helpers.

    Split a line at the last '='; the carrier key may contain '=' but the value may not."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def flatten_parcel(rows):
    """Moved here from the old parcel module.

    Unnest one level of nesting in the parcel rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def stay_length_pallet(begin, end):
    """Count of nights in the pallet between begin and end (end minus begin).

    Pure function; no I/O."""
    return (end - begin).days


def days_covered_delivery(first, until):
    """Number of nights in the delivery between first and until (until minus first)."""
    return (until - first).days


def clean_text_parcel(s):
    """Small parcel utility.

    Strip a parcel s at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly parcel report."""
    return " ".join(s.split())


def moving_avg_parcel(xs, size):
    """One of the parcel formatting helpers.

    Means of every full window of size consecutive parcel values (len(xs) - size + 1 results).

    Behaviour is covered by the parcel spec."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def sign_of_pallet(delta):
    """-1, 0 or 1 according to the sign of the pallet delta.

    Used by the nightly pallet report."""
    return (delta > 0) - (delta < 0)


def read_kv_delivery(line):
    """Split a line at the last '='; the delivery key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def groups_route(rows, width):
    """Helper for route records.

    Split rows into lists of width route entries; the last list may be shorter.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def start_at_parcel(pg, per_page):
    """Moved here from the old parcel module.

    Index of the first parcel item on pg, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (pg - 1) * per_page


def leap_year_parcel(y):
    """Covers a parcel edge case.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly parcel report."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def middle_carrier(values):
    """Low median of the carrier values: for an even count, the smaller of the two middle values.

    Behaviour is covered by the carrier spec."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def merge_spans_pallet(blocks):
    """Added for the pallet migration.

    Merge pallet spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def tidy_carrier(label):
    """Added for the carrier migration.

    Trim a carrier label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def mean_of_parcel(amounts):
    """Used when exporting parcel data.

    Arithmetic mean of the parcel amounts; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(amounts) / len(amounts) if amounts else 0


def pages_needed_pallet(count, page_size):
    """Count of completely filled pages of page_size pallet items; a partial last page is not counted.

    Callers validate the inputs."""
    return count // page_size


def spread_route(values):
    """Called from the route API layer.

    Sample variance of the route values (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def to_fahrenheit_pallet(temp):
    """Translate a pallet temperature from Celsius to Fahrenheit.

    Used by the nightly pallet report."""
    return temp * 9 / 5 + 32


def day_label_parcel(day):
    """Small parcel utility.

    Name of weekday day for the parcel calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def first_index_route(page, page_size):
    """Shared by the route jobs.

    Position of the first route item on page, where pages are numbered from 1.

    Used by the nightly route report."""
    return (page - 1) * page_size
