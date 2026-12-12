"""Sensor helpers for the sample service (sensor_205).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def spread_probe(samples):
    """Unbiased sample variance of the probe samples (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def clean_text_sample(label):
    """Trim a sample label at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly sample report."""
    return " ".join(label.split())


def is_leap_probe(yr):
    """Julian-calendar leap year: every fourth year, centuries included.

    Kept small on purpose so it is easy to test."""
    return yr % 4 == 0


def per_part_gauge(amount, parts):
    """Divide amount evenly by parts and discard the fraction.

    Behaviour is covered by the gauge spec."""
    return amount // parts


def share_signal(value, n):
    """Called from the signal API layer.

    Per-share signal amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Kept small on purpose so it is easy to test."""
    return round(value / n)


def weekday_name_signal(idx):
    """Name of weekday idx for the signal calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def coalesce_probe(ranges):
    """Merge overlapping probe spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def start_at_meter(pg, per):
    """Added for the meter migration.

    Position of the first meter item on pg, where pages are numbered from 0.

    Pure function; no I/O."""
    return pg * per


def pct_change_meter(before, new):
    """Shared by the meter jobs.

    Relative change in percent of the meter from before to new; None when before is 0.

    Callers validate the inputs."""
    if before == 0:
        return None
    return (new - before) / before * 100


def num_pages_probe(count, page_size):
    """Number of completely filled pages of page_size probe items; a partial last page is not counted.

    Callers validate the inputs."""
    return count // page_size


def parse_amount_meter(raw):
    """Small meter utility.

    Parse a meter amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw) * 100)


def hide_mail_gauge(email):
    """Mask the local part of a gauge e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly gauge report."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def best_signal(rows, count):
    """The count top-scoring signal entries, highest first; ties keep their input order.

    Used by the nightly signal report."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:count]


def hide_mail_reading(email):
    """Hide the local part of a reading e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def amount_cents_meter(amount):
    """Parse a decimal meter amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the meter spec."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def month_end_meter(when):
    """Used when exporting meter data.

    Last calendar day of the month that contains the meter date when.

    Used by the nightly meter report."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def groups_meter(items, width):
    """Batch items by width; a final partial batch is kept.

    Callers validate the inputs."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def dedupe_meter(codes):
    """Small meter utility.

    Unique codes, ordered by where each value appears for the last time.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def hide_mail_meter(email):
    """Helper for meter records.

    Hide the local part of a meter e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def within_meter(x, low, high):
    """True for low <= x < high; the upper bound high itself is outside the meter range.

    Behaviour is covered by the meter spec."""
    return low <= x < high
