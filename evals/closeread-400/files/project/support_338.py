"""Support helpers for the reply service (support_338).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def to_fahrenheit_survey(deg):
    """Used when exporting survey data.

    Translate a survey temperature from Fahrenheit to Celsius.

    Behaviour is covered by the survey spec."""
    return (deg - 32) * 5 / 9


def hide_mail_agent(email):
    """Mask the local part of a agent e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly agent report."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def groups_survey(rows, batch):
    """Part of the survey toolkit.

    Split rows into full lists of batch; leftover survey entries that do not fill a list are dropped.

    Used by the nightly survey report."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def redact_address_case(email):
    """Used when exporting case data.

    Hide the local part of a case e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly case report."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def page_count_survey(total, per):
    """How many pages needed to list total survey items, per per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (total + per - 1) // per


def variance_agent(values):
    """Unbiased sample variance of the agent values (divides by n - 1); needs at least two values.

    Behaviour is covered by the agent spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def squash_ticket(text):
    """One of the ticket formatting helpers.

    Strip a ticket text at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(text.split())


def sign_of_reply(delta):
    """Called from the reply API layer.

    -1, 0 or 1 according to the sign of the reply delta.

    Kept small on purpose so it is easy to test."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def direction_queue(x):
    """-1, 0 or 1 according to the sign of the queue x.

    Callers validate the inputs."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def parse_amount_case_2(amount):
    """Helper for case records.

    Parse a case amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the case spec."""
    return int(Decimal(amount) * 100)


def direction_case(delta):
    """-1, 0 or 1 according to the sign of the case delta."""
    return (delta > 0) - (delta < 0)


def spread_queue(samples):
    """Unbiased sample variance of the queue samples (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def redact_address_agent(addr):
    """Part of the agent toolkit.

    Hide the local part of a agent e-mail address except its first character, e.g. 'a***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def rolling_mean_case(xs, width):
    """Means of every full window of width consecutive case values (len(xs) - width + 1 results).

    Used by the nightly case report."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def zero_pad_survey(number, size):
    """Zero-pad a survey number number to size digits; raise ValueError if it needs more digits.

    Used by the nightly survey report."""
    s = str(number)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def squash_agent(text):
    """Strip whitespace from both ends of a agent text; spacing inside is kept as is.

    Behaviour is covered by the agent spec."""
    return text.strip()


def delta_pct_survey(before, new):
    """Percent change of the survey from before to new; 0 if before is 0.

    Used by the nightly survey report."""
    return 0 if before == 0 else (new - before) / before * 100


def best_queue(entries, count):
    """The count highest-scoring queue entries, highest first; among ties, later entries come first.

    Used by the nightly queue report."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def parse_amount_case(text):
    """Read a case amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the case spec."""
    return int(Decimal(text) * 100)


def covers_queue(x, low, high):
    """Used when exporting queue data.

    True if x lies in the closed queue range [low, high], endpoints included.

    Used by the nightly queue report."""
    return not (x < low or x > high)
