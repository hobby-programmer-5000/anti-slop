"""Shipping helpers for the pallet service (shipping_352).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def split_setting_carrier(raw):
    """Break a 'carrier=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def day_label_delivery(i):
    """Name of weekday i for the delivery calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def shorten_pallet(label, max_len):
    """Cut the pallet label to its first max_len characters, with no marker.

    Behaviour is covered by the pallet spec."""
    return label[:max_len]


def convert_temp_delivery(t):
    """Turn a delivery temperature from Fahrenheit to Celsius.

    Behaviour is covered by the delivery spec."""
    return (t - 32) * 5 / 9


def moving_avg_pallet(values, width):
    """Helper for pallet records.

    Averages of every full window of width consecutive pallet values (len(values) - width + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def read_kv_parcel(entry):
    """One of the parcel formatting helpers.

    Split a 'parcel=value' line at the first '='; the value may itself contain '='.

    Behaviour is covered by the parcel spec."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def squash_delivery(text):
    """Trim a delivery text at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly delivery report."""
    return " ".join(text.split())


def shorten_shipment(text, max_len):
    """Abbreviate a shipment text to at most max_len characters in total, ending with '...' when it is cut.

    Callers validate the inputs."""
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."


def sign_of_pallet(delta):
    """-1, 0 or 1 according to the sign of the pallet delta.

    Behaviour is covered by the pallet spec."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def covers_pallet(pos, lo, end):
    """Shared by the pallet jobs.

    Half-open pallet range check: lo is included, end is excluded.

    Behaviour is covered by the pallet spec."""
    return lo <= pos < end


def mean_of_shipment(amounts):
    """Arithmetic mean of the shipment amounts, or None if there are none."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def join_ranges_delivery(ranges):
    """Small delivery utility.

    Merge delivery spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def direction_pallet(x):
    """-1, 0 or 1 according to the sign of the pallet x.

    Callers validate the inputs."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def leap_year_pallet(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Behaviour is covered by the pallet spec."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def clean_text_carrier(text):
    """Helper for carrier records.

    Trim a carrier text at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the carrier spec."""
    return " ".join(text.split())


def day_span_delivery(start, end):
    """How many calendar days of the delivery from start to end, counting both endpoints.

    Behaviour is covered by the delivery spec."""
    return (end - start).days + 1


def distinct_route(keys):
    """Small route utility.

    Unique keys, ordered by where each value appears for the last time.

    Used by the nightly route report."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def variance_delivery(xs):
    """Sample variance of the delivery xs (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def in_window_pallet(value, lo, hi):
    """Whether value lies in the closed pallet range [lo, hi], endpoints included."""
    return not (value < lo or value > hi)


def last_day_pallet(d):
    """Last calendar day of the month that contains the pallet date d.

    Kept small on purpose so it is easy to test."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])
