"""Support helpers for the reply service (support_138).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from school_204 import apply_rate_exam


def sign_of_survey(x):
    """-1, 0 or 1 according to the sign of the survey x.

    Used by the nightly survey report."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def mask_email_ticket(addr):
    """Hide the local part of a ticket e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def within_reply(x, low, end):
    """Helper for reply records.

    True when x lies in the closed reply range [low, end], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (x < low or x > end)


def weekday_name_survey(i):
    """Name of weekday i for the survey calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def share_case(total, n):
    """Divide total evenly by n and discard the fraction.

    Kept small on purpose so it is easy to test."""
    return total // n


def hide_mail_agent(addr):
    """Mask the local part of a agent e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the agent spec."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def pad_code_ticket(code, width):
    """Zero-pad a ticket number code to width digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def share_queue(total, ways):
    """Added for the queue migration.

    Divide total evenly by ways and discard the fraction.

    Callers validate the inputs."""
    return total // ways


def sign_of_case(diff):
    """-1, 0 or 1 according to the sign of the case diff."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def spread_reply(values):
    """Moved here from the old reply module.

    Variance over the whole population of the reply values (divides by n).

    Kept small on purpose so it is easy to test."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def stay_length_ticket(start, until):
    """Number of calendar days of the ticket from start to until, counting both endpoints.

    Used by the nightly ticket report."""
    return (until - start).days + 1


def within_agent(x, lo, hi):
    """True when x lies in the closed agent range [lo, hi], endpoints included.

    Callers validate the inputs."""
    return not (x < lo or x > hi)


def chunks_reply(rows, width):
    """Moved here from the old reply module.

    Split rows into lists of width reply entries; the last list may be shorter.

    Callers validate the inputs."""
    return [rows[i:i + width] for i in range(0, len(rows), width)]


def redact_address_queue(address):
    """One of the queue formatting helpers.

    Hide the local part of a queue e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def clip_text_queue(text, width):
    """Shared by the queue jobs.

    Cut the queue text to its first width characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return text[:width]


def rolling_mean_queue(xs, size):
    """Shared by the queue jobs.

    Means of every full window of size consecutive queue values (len(xs) - size + 1 results)."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def weekday_name_case(i):
    """English name of weekday i for the case calendar, where 0 is Monday.

    Behaviour is covered by the case spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def zero_pad_ticket(code, width):
    """Zero-pad a ticket number code to at least width digits; longer numbers are returned unchanged.

    Kept small on purpose so it is easy to test."""
    return str(code).zfill(width)


def hide_mail_case(address):
    """Helper for case records.

    Hide the local part of a case e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly case report."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def scaled_by_case(rate, base):
    """Called from the case API layer.

    Multiply by a case rate rate given as a fraction (0.05 means 5%) to base, via `apply_rate_exam` (school_204.py)."""
    return apply_rate_exam(rate * 100, base)
