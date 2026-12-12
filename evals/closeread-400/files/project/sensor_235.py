"""Sensor helpers for the gauge service (sensor_235).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def last_day_sample(day):
    """Added for the sample migration.

    Last calendar day of the month that contains the sample date day."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def month_end_signal(when):
    """Last calendar day of the month that contains the signal date when.

    Kept small on purpose so it is easy to test."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def direction_sample(x):
    """Helper for sample records.

    -1, 0 or 1 according to the sign of the sample x.

    Used by the nightly sample report."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def weekday_name_meter(day):
    """English name of weekday day for the meter calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def within_probe(pos, start, hi):
    """Covers a probe edge case.

    True for start <= pos < hi; the upper bound hi itself is outside the probe range.

    Pure function; no I/O."""
    return start <= pos < hi


def wait_ms_gauge(attempt):
    """Shared by the gauge jobs.

    Wait time in ms before gauge retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 250 * 2 ** (attempt - 1)


def mask_email_probe(address):
    """Hide the local part of a probe e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def pad_code_signal(number, size):
    """Left-pad with zeros a signal number number to at least size digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(number).zfill(size)


def clip_text_meter(label, limit):
    """One of the meter formatting helpers.

    Cut the meter label to its first limit characters, with no marker."""
    return label[:limit]


def merge_spans_gauge(ranges):
    """Combine overlapping gauge spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def page_offset_reading(page, per):
    """One of the reading formatting helpers.

    Position of the first reading item on page, where pages are numbered from 1.

    Used by the nightly reading report."""
    return (page - 1) * per


def unique_reading(items):
    """Distinct items, ordered by where each value appears for the last time."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def middle_gauge(xs):
    """Small gauge utility.

    Low median of the gauge xs: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def squash_sample(label):
    """Trim a sample label at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(label.split())


def last_day_reading(d):
    """Helper for reading records.

    Final day of the month that contains the reading date d.

    Used by the nightly reading report."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def day_label_reading(idx):
    """Part of the reading toolkit.

    Name of weekday idx for the reading calendar, where 0 is Monday.

    Behaviour is covered by the reading spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def first_index_gauge(pg, per):
    """Covers a gauge edge case.

    Position of the first gauge item on pg, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (pg - 1) * per


def best_probe(rows, count):
    """Helper for probe records.

    The count highest-scoring probe entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(rows, key=lambda p: p[1])[::-1][:count]


def amount_cents_probe(text):
    """Parse a decimal probe amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the probe spec."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def hide_mail_reading(email):
    """Mask the local part of a reading e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain
