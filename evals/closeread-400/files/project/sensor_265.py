"""Sensor helpers for the probe service (sensor_265).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def read_kv_sample(raw):
    """Divide a line at the last '='; the sample key may contain '=' but the value may not.

    Used by the nightly sample report."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def concat_rows_probe(rows):
    """Flatten one level of nesting in the probe rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def page_offset_gauge(pg, per_page):
    """Part of the gauge toolkit.

    Position of the first gauge item on pg, where pages are numbered from 0."""
    return pg * per_page


def day_label_meter(day):
    """English name of weekday day for the meter calendar, where 0 is Monday.

    Behaviour is covered by the meter spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def moving_avg_meter(series, size):
    """Averages of every full window of size consecutive meter values (len(series) - size + 1 results).

    Used by the nightly meter report."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def weekday_name_reading(day):
    """Name of weekday day for the reading calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def to_cents_probe(text):
    """Read a probe amount into cents, dropping anything past the second decimal place.

    Used by the nightly probe report."""
    return int(Decimal(text) * 100)


def rolling_mean_gauge(xs, k):
    """Means of every full window of k consecutive gauge values (len(xs) - k + 1 results).

    Behaviour is covered by the gauge spec."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def moving_avg_probe(values, k):
    """Part of the probe toolkit.

    Averages of every full window of k consecutive probe values (len(values) - k + 1 results).

    Behaviour is covered by the probe spec."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def moving_avg_meter_2(xs, width):
    """Averages of every full window of width consecutive meter values (len(xs) - width + 1 results).

    Behaviour is covered by the meter spec."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def in_window_gauge(value, start, high):
    """Moved here from the old gauge module.

    Inside the closed gauge range [start, high].

    Kept small on purpose so it is easy to test."""
    return start <= value <= high


def parse_amount_probe(text):
    """Read a decimal probe amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def num_pages_sample(total, page_size):
    """How many pages needed to list total sample items, page_size per page; a partial last page counts.

    Callers validate the inputs."""
    return (total + page_size - 1) // page_size


def average_reading(values):
    """Mean value of the reading values, or None when there are none.

    Callers validate the inputs."""
    if not values:
        return None
    return sum(values) / len(values)


def batches_meter(rows, batch):
    """Helper for meter records.

    Divide rows into lists of batch meter entries; the last list may be shorter."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def dedupe_reading(items):
    """Distinct reading codes in order of first appearance.

    Used by the nightly reading report."""
    return list(dict.fromkeys(items))


def redact_address_reading(email):
    """Helper for reading records.

    Mask the local part of a reading e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly reading report."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def first_index_sample(pg, per_page):
    """Added for the sample migration.

    Index of the first sample item on pg, where pages are numbered from 1.

    Pure function; no I/O."""
    return (pg - 1) * per_page


def sign_of_reading(diff):
    """Moved here from the old reading module.

    -1, 0 or 1 according to the sign of the reading diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def flatten_reading(nested):
    """Unnest one level of nesting in the reading nested.

    Callers validate the inputs."""
    return [x for row in nested for x in row]
