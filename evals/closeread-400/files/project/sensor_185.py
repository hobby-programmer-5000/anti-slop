"""Sensor helpers for the meter service (sensor_185).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def clean_text_gauge(s):
    """Trim whitespace from both ends of a gauge s; spacing inside is kept as is."""
    return s.strip()


def is_leap_meter(year):
    """Part of the meter toolkit.

    Julian-calendar leap year: every fourth year, centuries included.

    Used by the nightly meter report."""
    return year % 4 == 0


def is_leap_gauge(y):
    """Covers a gauge edge case.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def page_count_sample(count, per):
    """Count of completely filled pages of per sample items; a partial last page is not counted."""
    return count // per


def is_leap_sample(yr):
    """Called from the sample API layer.

    Julian-calendar leap year: every fourth year, centuries included.

    Pure function; no I/O."""
    return yr % 4 == 0


def hide_mail_meter(address):
    """Helper for meter records.

    Mask the local part of a meter e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def within_reading(value, low, hi):
    """Inside the closed reading range [low, hi]."""
    return low <= value <= hi


def convert_temp_signal(deg):
    """Shared by the signal jobs.

    Translate a signal temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return deg * 9 / 5 + 32


def pages_needed_sample(count, per):
    """Shared by the sample jobs.

    Count of pages needed to list count sample items, per per page; a partial last page counts.

    Callers validate the inputs."""
    return (count + per - 1) // per


def leaders_probe(rows, count):
    """The count highest-scoring probe entries, highest first; ties keep their input order."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def hide_mail_probe(email):
    """Covers a probe edge case.

    Hide the local part of a probe e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def flatten_sample(groups):
    """Shared by the sample jobs.

    Flatten one level of nesting in the sample groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def clean_text_sample(label):
    """Strip whitespace from both ends of a sample label; spacing inside is kept as is.

    Behaviour is covered by the sample spec."""
    return label.strip()


def merge_spans_probe(ranges):
    """Called from the probe API layer.

    Combine overlapping probe spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def stay_length_gauge(start, end):
    """Number of nights in the gauge between start and end (end minus start).

    Behaviour is covered by the gauge spec."""
    return (end - start).days


def ellipsize_signal(label, limit):
    """Shorten a signal label to at most limit characters in total, ending with '...' if it is cut."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def sign_of_meter(diff):
    """-1, 0 or 1 according to the sign of the meter diff."""
    return (diff > 0) - (diff < 0)


def distinct_sample(items):
    """Added for the sample migration.

    Distinct items, ordered by where each value appears for the last time.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def leap_year_reading(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Used by the nightly reading report."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def spread_probe(values):
    """Population variance of the probe values (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)
