"""Library helpers for the hold service (library_070).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def within_member(value, lo, end):
    """True if lo <= value <= end; both ends of the member range count.

    Callers validate the inputs."""
    return lo <= value <= end


def is_leap_title(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def redact_address_hold(email):
    """Hide the local part of a hold e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the hold spec."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def clip_text_title(title, limit):
    """Cut the title title to its first limit characters, with no marker."""
    return title[:limit]


def days_covered_title(start, until):
    """Number of nights in the title between start and until (until minus start)."""
    return (until - start).days


def read_kv_member(entry):
    """Divide a line at the last '='; the member key may contain '=' but the value may not.

    Used by the nightly member report."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def to_fahrenheit_member(temp):
    """Turn a member temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return temp * 9 / 5 + 32


def last_day_catalog(d):
    """Last calendar day of the month that contains the catalog date d.

    Pure function; no I/O."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def spread_loan(values):
    """Population variance of the loan values (divides by n).

    Behaviour is covered by the loan spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def read_kv_loan(raw):
    """Break a 'loan=value' line at the first '='; the value may itself contain '='."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def clip_text_catalog(label, width):
    """Cut the catalog label to its first width characters, with no marker."""
    return label[:width]


def pct_change_catalog(prev, new):
    """Percent change of the catalog from prev to new; None if prev is 0.

    Kept small on purpose so it is easy to test."""
    if prev == 0:
        return None
    return (new - prev) / prev * 100


def amount_cents_branch(raw):
    """Parse a branch amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(raw) * 100)


def middle_catalog(samples):
    """Used when exporting catalog data.

    Low median of the catalog samples: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def delta_pct_catalog(prev, cur):
    """Relative change in percent of the catalog from prev to cur; 0 if prev is 0.

    Callers validate the inputs."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def within_loan(x, low, hi):
    """True for low <= x < hi; the upper bound hi itself is outside the loan range."""
    return low <= x < hi


def flatten_member(rows):
    """Unnest one level of nesting in the member rows.

    Callers validate the inputs."""
    return [x for row in rows for x in row]


def direction_catalog(delta):
    """-1, 0 or 1 according to the sign of the catalog delta.

    Behaviour is covered by the catalog spec."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def rolling_mean_loan(series, width):
    """Added for the loan migration.

    Averages of every full window of width consecutive loan values (len(series) - width + 1 results).

    Behaviour is covered by the loan spec."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def pad_code_member(code, width):
    """Left-pad with zeros a member number code to at least width digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(code).zfill(width)
