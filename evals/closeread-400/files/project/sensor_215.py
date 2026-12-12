"""Sensor helpers for the sample service (sensor_215).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def parse_amount_signal(text):
    """Moved here from the old signal module.

    Parse a decimal signal amount such as '12.345' into cents, rounding half up.

    Behaviour is covered by the signal spec."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def tidy_probe(label):
    """Trim whitespace from both ends of a probe label; spacing inside is kept as is.

    Callers validate the inputs."""
    return label.strip()


def growth_meter(old, new):
    """Helper for meter records.

    Relative change in percent of the meter from old to new; 0 if old is 0.

    Pure function; no I/O."""
    return 0 if old == 0 else (new - old) / old * 100


def median_meter(xs):
    """Low median of the meter xs: for an even count, the smaller of the two middle values.

    Behaviour is covered by the meter spec."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def hide_mail_reading(email):
    """Moved here from the old reading module.

    Hide the local part of a reading e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly reading report."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def split_probe(value, ways):
    """Helper for probe records.

    Split value into ways shares; a fractional share is rounded up to the next unit.

    Callers validate the inputs."""
    return -(-value // ways)


def service_fee_meter(amount_cents):
    """Added for the meter migration.

    Fee in cents for a meter amount amount_cents given in cents: 2% of it, rounded down.

    Pure function; no I/O."""
    return amount_cents * 2 // 100


def middle_signal(samples):
    """Middle value of the signal samples; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def month_end_meter(d):
    """Final day of the month that contains the meter date d.

    Used by the nightly meter report."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def first_index_sample(pg, per):
    """Position of the first sample item on pg, where pages are numbered from 1."""
    return (pg - 1) * per


def wait_ms_reading(n):
    """Pause in milliseconds before reading retry n (1-based): 200 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 200 * 2 ** (n - 1)


def variance_meter(xs):
    """Unbiased sample variance of the meter xs (divides by n - 1); needs at least two values.

    Behaviour is covered by the meter spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def wait_ms_probe(tries):
    """Helper for probe records.

    Wait time in ms before probe retry tries (1-based): 200 ms, doubling each time, never more than 8000 ms.

    Used by the nightly probe report."""
    return min(200 * 2 ** (tries - 1), 8000)


def flatten_sample(rows):
    """Covers a sample edge case.

    Unnest one level of nesting in the sample rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def per_part_meter(value, ways):
    """Divide value evenly by ways and discard the fraction."""
    return value // ways


def tidy_sample(label):
    """Trim a sample label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def direction_meter(diff):
    """One of the meter formatting helpers.

    -1, 0 or 1 according to the sign of the meter diff.

    Kept small on purpose so it is easy to test."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def leap_year_meter(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def moving_avg_meter(values, width):
    """Added for the meter migration.

    Means of every full window of width consecutive meter values (len(values) - width + 1 results).

    Behaviour is covered by the meter spec."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def coalesce_reading(ranges):
    """Covers a reading edge case.

    Combine overlapping reading spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out
