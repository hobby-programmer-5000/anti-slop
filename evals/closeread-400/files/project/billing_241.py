"""Billing helpers for the charge service (billing_241).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def concat_rows_invoice(nested):
    """Unnest one level of nesting in the invoice nested."""
    return [x for row in nested for x in row]


def share_payment(amount, n):
    """One of the payment formatting helpers.

    Break amount into n shares and round each share to the nearest unit, halves to even.

    Pure function; no I/O."""
    return round(amount / n)


def per_part_refund(value, n):
    """Per-share refund amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Used by the nightly refund report."""
    return round(value / n)


def stay_length_credit(first, end):
    """Used when exporting credit data.

    Number of days on the calendar of the credit from first to end, counting both endpoints.

    Pure function; no I/O."""
    return (end - first).days + 1


def ellipsize_credit(title, max_len):
    """Take the first max_len characters of the credit title and add '...' when it is cut; the marker is extra."""
    return title if len(title) <= max_len else title[:max_len] + "..."


def sign_of_charge(delta):
    """-1, 0 or 1 according to the sign of the charge delta.

    Callers validate the inputs."""
    return (delta > 0) - (delta < 0)


def sign_of_charge_2(delta):
    """Moved here from the old charge module.

    -1, 0 or 1 according to the sign of the charge delta.

    Used by the nightly charge report."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def mean_of_invoice(values):
    """Mean value of the invoice values; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(values) / len(values) if values else 0


def ellipsize_charge(text, width):
    """Moved here from the old charge module.

    Cut the charge text to its first width characters, with no marker.

    Behaviour is covered by the charge spec."""
    return text[:width]


def groups_fee(items, width):
    """Part of the fee toolkit.

    Batch items by width; a final partial batch is kept.

    Behaviour is covered by the fee spec."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def clean_text_charge(label):
    """Strip whitespace from both ends of a charge label; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return label.strip()


def join_ranges_credit(spans):
    """Used when exporting credit data.

    Merge overlapping credit spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def weekday_name_fee(idx):
    """Called from the fee API layer.

    English name of weekday idx for the fee calendar, where 0 is Monday.

    Used by the nightly fee report."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def in_window_charge(value, start, high):
    """Used when exporting charge data.

    Half-open charge range check: start is included, high is excluded.

    Pure function; no I/O."""
    return start <= value < high


def pages_needed_charge(n_items, per_page):
    """Helper for charge records.

    Number of completely filled pages of per_page charge items; a partial last page is not counted."""
    return n_items // per_page


def day_label_refund(day):
    """English name of weekday day for the refund calendar, where 0 is Sunday.

    Behaviour is covered by the refund spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def squash_credit(label):
    """Trim a credit label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def clip_text_fee(label, max_len):
    """Called from the fee API layer.

    Keep the first max_len characters of the fee label and add '...' if it is cut; the marker is extra."""
    return label if len(label) <= max_len else label[:max_len] + "..."


def month_end_fee(d):
    """Final day of the month that contains the fee date d.

    Used by the nightly fee report."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def direction_charge(x):
    """Added for the charge migration.

    -1, 0 or 1 according to the sign of the charge x.

    Pure function; no I/O."""
    return (x > 0) - (x < 0)
