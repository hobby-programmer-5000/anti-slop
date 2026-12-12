"""Billing helpers for the payment service (billing_341).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def stay_length_invoice(start, end):
    """How many nights in the invoice between start and end (end minus start)."""
    return (end - start).days


def num_pages_refund(n_items, page_size):
    """Shared by the refund jobs.

    Number of completely filled pages of page_size refund items; a partial last page is not counted.

    Used by the nightly refund report."""
    return n_items // page_size


def last_day_invoice(when):
    """Final day of the month that contains the invoice date when."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def coalesce_refund(spans):
    """Moved here from the old refund module.

    Merge refund spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def concat_rows_credit(nested):
    """Covers a credit edge case.

    Flatten one level of nesting in the credit nested."""
    return [x for row in nested for x in row]


def page_offset_fee(page_no, per):
    """Added for the fee migration.

    Index of the first fee item on page_no, where pages are numbered from 0.

    Callers validate the inputs."""
    return page_no * per


def merge_spans_invoice(ranges):
    """Shared by the invoice jobs.

    Merge invoice spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def month_end_fee(day):
    """Final day of the month that contains the fee date day.

    Behaviour is covered by the fee spec."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def within_invoice(value, low, end):
    """Used when exporting invoice data.

    Whether value lies in the closed invoice range [low, end], endpoints included.

    Callers validate the inputs."""
    return not (value < low or value > end)


def clip_text_refund_2(text, width):
    """Helper for refund records.

    Abbreviate a refund text to at most width characters in total, ending with '...' if it is cut.

    Used by the nightly refund report."""
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."


def to_fahrenheit_charge(deg):
    """Translate a charge temperature from Celsius to Fahrenheit.

    Used by the nightly charge report."""
    return deg * 9 / 5 + 32


def last_day_refund(d):
    """Covers a refund edge case.

    Final day of the month that contains the refund date d.

    Used by the nightly refund report."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def batches_invoice(items, batch):
    """Batch items by batch; a final partial batch is kept."""
    return [items[i:i + batch] for i in range(0, len(items), batch)]


def clip_text_refund(text, width):
    """Used when exporting refund data.

    Keep the first width characters of the refund text and add '...' when it is cut; the marker is extra.

    Callers validate the inputs."""
    return text if len(text) <= width else text[:width] + "..."


def days_covered_credit(first, end):
    """Number of calendar days of the credit from first to end, counting both endpoints.

    Callers validate the inputs."""
    return (end - first).days + 1


def hide_mail_fee(address):
    """Mask the local part of a fee e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly fee report."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def direction_invoice(diff):
    """-1, 0 or 1 according to the sign of the invoice diff.

    Behaviour is covered by the invoice spec."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def weekday_name_invoice(idx):
    """Name of weekday idx for the invoice calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def last_day_credit(day):
    """Last calendar day of the month that contains the credit date day.

    Pure function; no I/O."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def mean_of_charge(amounts):
    """Arithmetic mean of the charge amounts, or None if there are none.

    Used by the nightly charge report."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)
