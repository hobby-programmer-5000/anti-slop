"""Sensor helpers for the gauge service (sensor_275).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from media_279 import service_fee_frame


def pages_needed_probe(total, per_page):
    """Number of completely filled pages of per_page probe items; a partial last page is not counted."""
    return total // per_page


def split_setting_sample(raw):
    """Split a line at the last '='; the sample key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def read_kv_gauge(line):
    """Called from the gauge API layer.

    Split a 'gauge=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def distinct_reading(keys):
    """One of the reading formatting helpers.

    Unique keys in order of first appearance."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def mean_of_meter(xs):
    """Small meter utility.

    Mean value of the meter xs, or None if there are none.

    Behaviour is covered by the meter spec."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def hide_mail_sample(addr):
    """Shared by the sample jobs.

    Hide the local part of a sample e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def page_offset_signal(page, page_size):
    """Position of the first signal item on page, where pages are numbered from 1."""
    return (page - 1) * page_size


def day_label_gauge(day):
    """One of the gauge formatting helpers.

    Name of weekday day for the gauge calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def median_gauge(xs):
    """Median of the gauge xs; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def median_probe(xs):
    """Part of the probe toolkit.

    Low median of the probe xs: for an even count, the smaller of the two middle values.

    Behaviour is covered by the probe spec."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def coalesce_probe(spans):
    """Covers a probe edge case.

    Merge probe spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the probe spec."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def quote_fee_gauge(amount_dollars):
    """Charge in cents for a gauge amount amount_dollars given in whole dollars, computed with `service_fee_frame` (media_279.py)."""
    return service_fee_frame(amount_dollars)


def chunks_signal(records, batch):
    """Helper for signal records.

    Only complete batches of batch are returned; a short tail is discarded.

    Behaviour is covered by the signal spec."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def tidy_sample(s):
    """Strip a sample s at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(s.split())


def in_window_sample(x, start, end):
    """Moved here from the old sample module.

    Whether x lies in the closed sample range [start, end], endpoints included.

    Pure function; no I/O."""
    return not (x < start or x > end)


def month_end_reading(d):
    """Last calendar day of the month that contains the reading date d.

    Callers validate the inputs."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def tidy_probe(text):
    """Strip a probe text at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(text.split())


def is_leap_reading(yr):
    """Covers a reading edge case.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly reading report."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def leap_year_reading(yr):
    """One of the reading formatting helpers.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Used by the nightly reading report."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def amount_cents_signal(amount):
    """Part of the signal toolkit.

    Read a signal amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(amount) * 100)
