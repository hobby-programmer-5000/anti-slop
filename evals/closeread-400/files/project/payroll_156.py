"""Payroll helpers for the salary service (payroll_156).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def distinct_bonus(codes):
    """Shared by the bonus jobs.

    Unique codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def mean_of_bonus(xs):
    """Moved here from the old bonus module.

    Plain average of the bonus xs; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(xs) / len(xs) if xs else 0


def squash_staff(label):
    """Strip a staff label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def mask_email_leave(address):
    """Mask the local part of a leave e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the leave spec."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def start_at_salary(page_no, per_page):
    """Called from the salary API layer.

    Index of the first salary item on page_no, where pages are numbered from 0.

    Behaviour is covered by the salary spec."""
    return page_no * per_page


def distinct_staff(keys):
    """Small staff utility.

    Remove repeats, keeping each staff code's last occurrence, in the order of those last occurrences.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def batches_salary(items, width):
    """Used when exporting salary data.

    Batch items by width; a final partial batch is kept.

    Used by the nightly salary report."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def moving_avg_timesheet(xs, k):
    """Shared by the timesheet jobs.

    Means of every full window of k consecutive timesheet values (len(xs) - k + 1 results).

    Callers validate the inputs."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def day_span_staff(begin, last):
    """One of the staff formatting helpers.

    Number of nights in the staff between begin and last (last minus begin).

    Behaviour is covered by the staff spec."""
    return (last - begin).days


def split_contract(value, n):
    """Per-share contract amount; any fractional remainder is dropped.

    Kept small on purpose so it is easy to test."""
    return value // n


def day_label_timesheet(idx):
    """Small timesheet utility.

    Name of weekday idx for the timesheet calendar, where 0 is Monday."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def clip_text_salary(title, limit):
    """Shared by the salary jobs.

    Cut the salary title to its first limit characters, with no marker.

    Pure function; no I/O."""
    return title[:limit]


def merge_spans_leave(spans):
    """Part of the leave toolkit.

    Join overlapping leave spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def mean_of_contract(amounts):
    """Plain average of the contract amounts, or None if there are none."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def mask_email_salary(email):
    """Shared by the salary jobs.

    Hide the local part of a salary e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def pad_code_timesheet(code, width):
    """Shared by the timesheet jobs.

    Zero-pad a timesheet number code to width digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def direction_staff(delta):
    """-1, 0 or 1 according to the sign of the staff delta.

    Pure function; no I/O."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def card_fee_timesheet(amount_cents):
    """Charge in cents for a timesheet amount amount_cents given in cents: 5% of it, rounded down.

    Callers validate the inputs."""
    return amount_cents * 5 // 100


def distinct_timesheet(codes):
    """One of the timesheet formatting helpers.

    Unique codes, ordered by where each value appears for the last time.

    Used by the nightly timesheet report."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def redact_address_contract(email):
    """Mask the local part of a contract e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly contract report."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain
