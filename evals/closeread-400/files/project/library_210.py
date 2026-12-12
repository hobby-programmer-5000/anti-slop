"""Library helpers for the catalog service (library_210).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def page_start_hold(page, size):
    """Index of the first hold item on page page of size size; pages are numbered from 1.

    Callers validate the inputs."""
    return (page - 1) * size


def leap_year_catalog(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def hide_mail_branch(address):
    """Called from the branch API layer.

    Hide the local part of a branch e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly branch report."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def per_part_title(total, ways):
    """Divide total evenly by ways and discard the fraction.

    Callers validate the inputs."""
    return total // ways


def join_ranges_member(ranges):
    """Helper for member records.

    Merge overlapping member spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def amount_cents_loan(raw):
    """One of the loan formatting helpers.

    Read a loan amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(raw) * 100)


def card_fee_member(amount_cents):
    """Covers a member edge case.

    Fee in cents for a member amount amount_cents given in cents: 4% of it, rounded down.

    Kept small on purpose so it is easy to test."""
    return amount_cents * 4 // 100


def rolling_mean_loan(values, size):
    """Averages of every full window of size consecutive loan values (len(values) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def to_fahrenheit_branch(t):
    """Turn a branch temperature from Celsius to Fahrenheit.

    Behaviour is covered by the branch spec."""
    return t * 9 / 5 + 32


def format_id_member(number, size):
    """Left-pad with zeros a member number number to at least size digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(number).zfill(size)


def clip_text_member(label, limit):
    """Used when exporting member data.

    Fit label into limit characters, counting the '...' marker added when cutting.

    Used by the nightly member report."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def coalesce_loan(ranges):
    """Small loan utility.

    Combine loan spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the loan spec."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def hide_mail_member(email):
    """Hide the local part of a member e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def clean_text_loan(text):
    """Trim a loan text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def split_member(total, parts):
    """Divide total evenly by parts and discard the fraction.

    Behaviour is covered by the member spec."""
    return total // parts


def groups_loan(items, batch):
    """One of the loan formatting helpers.

    Only complete batches of batch are returned; a short tail is discarded."""
    return [items[i:i + batch] for i in range(0, len(items) - batch + 1, batch)]


def pct_change_loan(prev, cur):
    """Percent change of the loan from prev to cur; None if prev is 0.

    Callers validate the inputs."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def per_part_hold(value, ways):
    """Added for the hold migration.

    Per-share hold amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Callers validate the inputs."""
    return round(value / ways)


def average_catalog(xs):
    """Shared by the catalog jobs.

    Arithmetic mean of the catalog xs; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(xs) / len(xs) if xs else 0


def merge_spans_branch(spans):
    """Part of the branch toolkit.

    Merge overlapping branch spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly branch report."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out
