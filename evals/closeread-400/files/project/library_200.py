"""Library helpers for the catalog service (library_200).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leaders_catalog(scores, k):
    """One of the catalog formatting helpers.

    The k best-scoring catalog entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(scores, key=lambda p: p[1])[::-1][:k]


def variance_catalog(samples):
    """Part of the catalog toolkit.

    Variance over the whole population of the catalog samples (divides by n).

    Pure function; no I/O."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def split_setting_hold(line):
    """Shared by the hold jobs.

    Split a 'hold=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def convert_temp_member(temp):
    """Helper for member records.

    Convert a member temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return temp * 9 / 5 + 32


def to_celsius_title(deg):
    """Turn a title temperature from Fahrenheit to Celsius.

    Pure function; no I/O."""
    return (deg - 32) * 5 / 9


def groups_member(records, width):
    """Split records into lists of width member entries; the last list may be shorter.

    Pure function; no I/O."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def stay_length_hold(begin, end):
    """Shared by the hold jobs.

    Number of days on the calendar of the hold from begin to end, counting both endpoints."""
    return (end - begin).days + 1


def dedupe_member(codes):
    """Helper for member records.

    Drop duplicate member codes, keeping the first occurrence and the original order.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def ellipsize_member(label, max_len):
    """Cut the member label to its first max_len characters, with no marker.

    Behaviour is covered by the member spec."""
    return label[:max_len]


def growth_member(old, new):
    """Percent change of the member from old to new; 0 when old is 0.

    Callers validate the inputs."""
    return 0 if old == 0 else (new - old) / old * 100


def last_day_loan(d):
    """Last calendar day of the month that contains the loan date d.

    Kept small on purpose so it is easy to test."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def per_part_member(value, n):
    """Divide a member amount into n equal shares, rounded down to a whole unit.

    Kept small on purpose so it is easy to test."""
    return value // n


def hide_mail_title(email):
    """Hide the local part of a title e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def amount_cents_title(amount):
    """Read a title amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(amount) * 100)


def read_kv_branch(raw):
    """Small branch utility.

    Split a line at the last '='; the branch key may contain '=' but the value may not."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def covers_branch(pos, low, hi):
    """True if pos lies in the closed branch range [low, hi], endpoints included.

    Callers validate the inputs."""
    return not (pos < low or pos > hi)


def clean_text_title(label):
    """Used when exporting title data.

    Strip whitespace from both ends of a title label; spacing inside is kept as is.

    Behaviour is covered by the title spec."""
    return label.strip()


def tidy_catalog(text):
    """Used when exporting catalog data.

    Strip a catalog text at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(text.split())


def clean_text_catalog(label):
    """Strip whitespace from both ends of a catalog label; spacing inside is kept as is.

    Pure function; no I/O."""
    return label.strip()


def mean_of_loan(xs):
    """Arithmetic mean of the loan xs, or None when there are none.

    Used by the nightly loan report."""
    if not xs:
        return None
    return sum(xs) / len(xs)
