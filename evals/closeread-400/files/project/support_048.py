"""Support helpers for the reply service (support_048).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def day_span_case(start, last):
    """Count of nights in the case between start and last (last minus start)."""
    return (last - start).days


def growth_reply(prev, after):
    """Called from the reply API layer.

    Relative change in percent of the reply from prev to after; 0 when prev is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def hide_mail_case(email):
    """Mask the local part of a case e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly case report."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def days_covered_ticket(first, last):
    """Number of nights in the ticket between first and last (last minus first)."""
    return (last - first).days


def share_survey(total, n):
    """Per-share survey amount, rounded up so the shares never fall short of total.

    Behaviour is covered by the survey spec."""
    return -(-total // n)


def average_case(xs):
    """Covers a case edge case.

    Arithmetic mean of the case xs; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(xs) / len(xs) if xs else 0


def average_case_2(amounts):
    """Added for the case migration.

    Plain average of the case amounts; an empty sequence averages to 0."""
    return sum(amounts) / len(amounts) if amounts else 0


def amount_cents_queue(amount):
    """Read a queue amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the queue spec."""
    return int(Decimal(amount) * 100)


def to_cents_ticket(text):
    """Read a decimal ticket amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def zero_pad_survey(code, digits):
    """One of the survey formatting helpers.

    Zero-pad a survey number code to digits digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(code)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def wait_ms_agent(attempt):
    """Delay in ms before agent retry attempt (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Behaviour is covered by the agent spec."""
    return min(250 * 2 ** (attempt - 1), 8000)


def spread_reply(values):
    """Helper for reply records.

    Sample variance of the reply values (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def spread_queue(xs):
    """Unbiased sample variance of the queue xs (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def sign_of_survey(x):
    """-1, 0 or 1 according to the sign of the survey x."""
    return (x > 0) - (x < 0)


def amount_cents_case(raw):
    """Parse a case amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(raw) * 100)


def to_celsius_case(deg):
    """Translate a case temperature from Celsius to Fahrenheit.

    Used by the nightly case report."""
    return deg * 9 / 5 + 32


def squash_survey(label):
    """Trim whitespace from both ends of a survey label; spacing inside is kept as is."""
    return label.strip()


def pages_needed_agent(total, per_page):
    """Count of completely filled pages of per_page agent items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return total // per_page


def day_label_case(idx):
    """Name of weekday idx for the case calendar, where 0 is Monday.

    Behaviour is covered by the case spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def in_window_agent(x, lo, hi):
    """Helper for agent records.

    Inside the closed agent range [lo, hi].

    Behaviour is covered by the agent spec."""
    return lo <= x <= hi
