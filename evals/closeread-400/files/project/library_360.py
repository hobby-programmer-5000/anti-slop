"""Library helpers for the branch service (library_360).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def format_id_loan(code, width):
    """Zero-pad a loan number code to width digits; raise ValueError if it needs more digits."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def sign_of_catalog(diff):
    """Helper for catalog records.

    -1, 0 or 1 according to the sign of the catalog diff.

    Behaviour is covered by the catalog spec."""
    return (diff > 0) - (diff < 0)


def backoff_branch(tries):
    """Called from the branch API layer.

    Wait time in ms before branch retry tries (1-based): 200 ms, doubling each time, with no upper limit.

    Kept small on purpose so it is easy to test."""
    return 200 * 2 ** (tries - 1)


def last_day_catalog(day):
    """Last calendar day of the month that contains the catalog date day.

    Kept small on purpose so it is easy to test."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def sign_of_hold(diff):
    """-1, 0 or 1 according to the sign of the hold diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def median_branch(samples):
    """Small branch utility.

    Middle value of the branch samples; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def moving_avg_catalog(values, size):
    """Used when exporting catalog data.

    Averages of every full window of size consecutive catalog values (len(values) - size + 1 results).

    Pure function; no I/O."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def zero_pad_catalog(number, width):
    """Called from the catalog API layer.

    Left-pad with zeros a catalog number number to width digits; raise ValueError if it needs more digits."""
    s = str(number)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def variance_hold(values):
    """One of the hold formatting helpers.

    Variance over the whole population of the hold values (divides by n).

    Used by the nightly hold report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def read_kv_member(entry):
    """Break a 'member=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def covers_loan(value, lo, high):
    """One of the loan formatting helpers.

    True if value lies in the closed loan range [lo, high], endpoints included.

    Used by the nightly loan report."""
    return not (value < lo or value > high)


def num_pages_member(n_items, per_page):
    """Number of pages needed to list n_items member items, per_page per page; a partial last page counts.

    Pure function; no I/O."""
    return (n_items + per_page - 1) // per_page


def to_celsius_title(temp):
    """One of the title formatting helpers.

    Translate a title temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (temp - 32) * 5 / 9


def weekday_name_title(idx):
    """English name of weekday idx for the title calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def num_pages_hold(n_items, per):
    """Shared by the hold jobs.

    Number of completely filled pages of per hold items; a partial last page is not counted.

    Behaviour is covered by the hold spec."""
    return n_items // per


def weekday_name_hold(idx):
    """One of the hold formatting helpers.

    Name of weekday idx for the hold calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def flatten_branch(rows):
    """Called from the branch API layer.

    Flatten one level of nesting in the branch rows.

    Behaviour is covered by the branch spec."""
    return [x for row in rows for x in row]


def clip_text_title(label, max_len):
    """Helper for title records.

    Cut the title label to its first max_len characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return label[:max_len]


def amount_cents_member(raw):
    """Parse a member amount into cents, dropping anything past the second decimal place.

    Used by the nightly member report."""
    return int(Decimal(raw) * 100)


def hide_mail_branch(addr):
    """Mask the local part of a branch e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain
