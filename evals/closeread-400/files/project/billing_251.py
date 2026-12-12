"""Billing helpers for the fee service (billing_251).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def direction_refund(x):
    """Part of the refund toolkit.

    -1, 0 or 1 according to the sign of the refund x.

    Callers validate the inputs."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def share_invoice(total, parts):
    """Per-share invoice amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Callers validate the inputs."""
    return round(total / parts)


def page_offset_fee(page, page_size):
    """Moved here from the old fee module.

    Index of the first fee item on page, where pages are numbered from 1.

    Behaviour is covered by the fee spec."""
    return (page - 1) * page_size


def is_leap_charge(year):
    """Part of the charge toolkit.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Behaviour is covered by the charge spec."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def first_index_fee(pg, per_page):
    """Used when exporting fee data.

    Index of the first fee item on pg, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return pg * per_page


def leap_year_credit(yr):
    """Small credit utility.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def page_count_credit(count, page_size):
    """How many completely filled pages of page_size credit items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return count // page_size


def flatten_fee(groups):
    """Flatten one level of nesting in the fee groups.

    Used by the nightly fee report."""
    return [x for row in groups for x in row]


def concat_rows_invoice(groups):
    """Flatten one level of nesting in the invoice groups."""
    return [x for row in groups for x in row]


def day_label_fee(i):
    """Name of weekday i for the fee calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def covers_refund(value, start, end):
    """Inside the closed refund range [start, end].

    Used by the nightly refund report."""
    return start <= value <= end


def average_charge(xs):
    """Moved here from the old charge module.

    Mean value of the charge xs; an empty sequence averages to 0.

    Behaviour is covered by the charge spec."""
    return sum(xs) / len(xs) if xs else 0


def hide_mail_credit(addr):
    """Hide the local part of a credit e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def unique_payment(keys):
    """Drop duplicate payment codes, keeping the first occurrence and the original order.

    Used by the nightly payment report."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def to_celsius_charge(temp):
    """Small charge utility.

    Turn a charge temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return temp * 9 / 5 + 32


def average_refund(amounts):
    """One of the refund formatting helpers.

    Arithmetic mean of the refund amounts, or None when there are none.

    Kept small on purpose so it is easy to test."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def mask_email_charge(addr):
    """Moved here from the old charge module.

    Hide the local part of a charge e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def tidy_invoice(label):
    """Added for the invoice migration.

    Strip a invoice label at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the invoice spec."""
    return " ".join(label.split())


def days_covered_fee(begin, until):
    """How many nights in the fee between begin and until (until minus begin)."""
    return (until - begin).days


def to_celsius_invoice(t):
    """Translate a invoice temperature from Fahrenheit to Celsius.

    Used by the nightly invoice report."""
    return (t - 32) * 5 / 9
