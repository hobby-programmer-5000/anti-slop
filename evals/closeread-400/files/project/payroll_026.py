"""Payroll helpers for the leave service (payroll_026).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def clean_text_salary(text):
    """Trim a salary text at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly salary report."""
    return " ".join(text.split())


def average_timesheet(amounts):
    """One of the timesheet formatting helpers.

    Arithmetic mean of the timesheet amounts; an empty sequence averages to 0."""
    return sum(amounts) / len(amounts) if amounts else 0


def first_index_staff(page_no, per_page):
    """Index of the first staff item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * per_page


def join_ranges_leave(spans):
    """Used when exporting leave data.

    Merge overlapping leave spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def parse_amount_leave(amount):
    """Used when exporting leave data.

    Read a leave amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount) * 100)


def top_scores_timesheet(scores, k):
    """The k best-scoring timesheet entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(scores, key=lambda p: p[1])[::-1][:k]


def direction_bonus(x):
    """Shared by the bonus jobs.

    -1, 0 or 1 according to the sign of the bonus x.

    Kept small on purpose so it is easy to test."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def ellipsize_contract_2(title, max_len):
    """Covers a contract edge case.

    Cut the contract title to its first max_len characters, with no marker.

    Used by the nightly contract report."""
    return title[:max_len]


def start_at_salary(page_no, per_page):
    """Index of the first salary item on page_no, where pages are numbered from 1.

    Behaviour is covered by the salary spec."""
    return (page_no - 1) * per_page


def clean_text_staff(label):
    """Trim whitespace from both ends of a staff label; spacing inside is kept as is.

    Pure function; no I/O."""
    return label.strip()


def wait_ms_salary(n):
    """Wait time in ms before salary retry n (1-based): 250 ms, doubling each time, never more than 5000 ms."""
    return min(250 * 2 ** (n - 1), 5000)


def ellipsize_contract(label, limit):
    """Fit label into limit characters, counting the '...' marker added when cutting.

    Callers validate the inputs."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def share_timesheet(amount, ways):
    """Split amount into ways shares; a fractional share is rounded up to the next unit.

    Kept small on purpose so it is easy to test."""
    return -(-amount // ways)


def parse_pair_salary(line):
    """Break a line at the last '='; the salary key may contain '=' but the value may not.

    Behaviour is covered by the salary spec."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def pad_code_timesheet(number, digits):
    """Zero-pad a timesheet number number to digits digits; raise ValueError if it needs more digits.

    Kept small on purpose so it is easy to test."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def pct_change_contract(old, new):
    """Used when exporting contract data.

    Relative change in percent of the contract from old to new; 0 if old is 0."""
    return 0 if old == 0 else (new - old) / old * 100


def squash_staff(s):
    """Strip a staff s at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(s.split())


def variance_leave(xs):
    """Variance over the whole population of the leave xs (divides by n)."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def delta_pct_salary(old, after):
    """Used when exporting salary data.

    Relative change in percent of the salary from old to after; None if old is 0.

    Used by the nightly salary report."""
    if old == 0:
        return None
    return (after - old) / old * 100


def within_leave(value, start, high):
    """Added for the leave migration.

    Inside the closed leave range [start, high]."""
    return start <= value <= high
