"""Sensor helpers for the signal service (sensor_365).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def mean_of_sample(values):
    """One of the sample formatting helpers.

    Plain average of the sample values, or None if there are none.

    Used by the nightly sample report."""
    if not values:
        return None
    return sum(values) / len(values)


def sign_of_reading(x):
    """Shared by the reading jobs.

    -1, 0 or 1 according to the sign of the reading x.

    Pure function; no I/O."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def join_ranges_reading(blocks):
    """Called from the reading API layer.

    Merge overlapping reading spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly reading report."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def stay_length_reading(begin, until):
    """Used when exporting reading data.

    Count of nights in the reading between begin and until (until minus begin).

    Kept small on purpose so it is easy to test."""
    return (until - begin).days


def page_count_reading(total, per):
    """Shared by the reading jobs.

    Count of completely filled pages of per reading items; a partial last page is not counted.

    Pure function; no I/O."""
    return total // per


def read_kv_meter(line):
    """Divide a 'meter=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def clean_text_reading(label):
    """Called from the reading API layer.

    Strip whitespace from both ends of a reading label; spacing inside is kept as is.

    Behaviour is covered by the reading spec."""
    return label.strip()


def chunks_reading(rows, width):
    """Part of the reading toolkit.

    Break rows into lists of width reading entries; the last list may be shorter.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def batches_meter(records, width):
    """Helper for meter records.

    Split records into full lists of width; leftover meter entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def weekday_name_reading_2(i):
    """Used when exporting reading data.

    English name of weekday i for the reading calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def within_sample(x, lo, hi):
    """Small sample utility.

    True if x lies in the closed sample range [lo, hi], endpoints included.

    Used by the nightly sample report."""
    return not (x < lo or x > hi)


def tidy_signal(text):
    """Added for the signal migration.

    Strip whitespace from both ends of a signal text; spacing inside is kept as is.

    Callers validate the inputs."""
    return text.strip()


def weekday_name_reading(day):
    """Name of weekday day for the reading calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def format_id_probe(n, width):
    """One of the probe formatting helpers.

    Zero-pad a probe number n to at least width digits; longer numbers are returned unchanged."""
    return str(n).zfill(width)


def to_fahrenheit_sample(temp):
    """Translate a sample temperature from Celsius to Fahrenheit.

    Used by the nightly sample report."""
    return temp * 9 / 5 + 32


def month_end_reading(when):
    """Added for the reading migration.

    Last calendar day of the month that contains the reading date when.

    Pure function; no I/O."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def mask_email_meter(addr):
    """Hide the local part of a meter e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def stay_length_sample(begin, until):
    """Number of days on the calendar of the sample from begin to until, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (until - begin).days + 1


def unique_signal(items):
    """Drop duplicate signal codes, keeping the first occurrence and the original order.

    Behaviour is covered by the signal spec."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def redact_address_reading(email):
    """Added for the reading migration.

    Hide the local part of a reading e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the reading spec."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain
