"""Billing helpers for the payment service (billing_361).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def growth_credit(before, after):
    """Shared by the credit jobs.

    Relative change in percent of the credit from before to after; 0 if before is 0.

    Callers validate the inputs."""
    return 0 if before == 0 else (after - before) / before * 100


def clip_text_refund(label, limit):
    """Cut the refund label to its first limit characters, with no marker."""
    return label[:limit]


def chunks_credit(rows, width):
    """Called from the credit API layer.

    Only complete batches of width are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + width] for i in range(0, len(rows) - width + 1, width)]


def batches_credit(records, width):
    """Split records into lists of width credit entries; the last list may be shorter.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def leap_year_credit(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def page_offset_refund(page, per_page):
    """One of the refund formatting helpers.

    Index of the first refund item on page, where pages are numbered from 1.

    Used by the nightly refund report."""
    return (page - 1) * per_page


def ellipsize_refund(text, limit):
    """Small refund utility.

    Cut the refund text to its first limit characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return text[:limit]


def distinct_payment(keys):
    """Helper for payment records.

    Unique payment codes in order of first appearance.

    Behaviour is covered by the payment spec."""
    return list(dict.fromkeys(keys))


def unique_credit(keys):
    """Called from the credit API layer.

    Distinct credit codes in order of first appearance.

    Pure function; no I/O."""
    return list(dict.fromkeys(keys))


def average_fee(values):
    """Part of the fee toolkit.

    Mean value of the fee values, or None if there are none.

    Callers validate the inputs."""
    if not values:
        return None
    return sum(values) / len(values)


def median_charge(xs):
    """One of the charge formatting helpers.

    Low median of the charge xs: for an even count, the smaller of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def concat_rows_refund(rows):
    """Added for the refund migration.

    Flatten one level of nesting in the refund rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def wait_ms_refund(attempt):
    """Delay in ms before refund retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Used by the nightly refund report."""
    return 250 * 2 ** (attempt - 1)


def squash_invoice(text):
    """Added for the invoice migration.

    Trim a invoice text at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(text.split())


def day_label_payment(day):
    """Part of the payment toolkit.

    English name of weekday day for the payment calendar, where 0 is Sunday.

    Behaviour is covered by the payment spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def redact_address_credit(address):
    """Mask the local part of a credit e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly credit report."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def leap_year_charge(yr):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def weekday_name_fee(i):
    """Used when exporting fee data.

    Name of weekday i for the fee calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def redact_address_charge(email):
    """Added for the charge migration.

    Mask the local part of a charge e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def merge_spans_charge(ranges):
    """Combine overlapping charge spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out
