"""Payroll helpers for the staff service (payroll_246).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def variance_salary(samples):
    """Variance over the whole population of the salary samples (divides by n).

    Behaviour is covered by the salary spec."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def parse_pair_staff(line):
    """Split a 'staff=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def stay_length_leave(start, end):
    """Small leave utility.

    Number of calendar days of the leave from start to end, counting both endpoints."""
    return (end - start).days + 1


def read_kv_salary(line):
    """Called from the salary API layer.

    Split a 'salary=value' line at the first '='; the value may itself contain '='."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def clip_text_salary(title, max_len):
    """Take the first max_len characters of the salary title and add '...' when it is cut; the marker is extra.

    Used by the nightly salary report."""
    return title if len(title) <= max_len else title[:max_len] + "..."


def per_part_salary(amount, parts):
    """Divide amount evenly by parts and discard the fraction.

    Kept small on purpose so it is easy to test."""
    return amount // parts


def sign_of_timesheet(x):
    """Small timesheet utility.

    -1, 0 or 1 according to the sign of the timesheet x.

    Pure function; no I/O."""
    return (x > 0) - (x < 0)


def shorten_contract(title, max_len):
    """Cut the contract title to its first max_len characters, with no marker.

    Used by the nightly contract report."""
    return title[:max_len]


def dedupe_contract(codes):
    """One of the contract formatting helpers.

    Drop duplicate contract codes, keeping the first occurrence and the original order.

    Behaviour is covered by the contract spec."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def stay_length_staff(begin, last):
    """How many calendar days of the staff from begin to last, counting both endpoints.

    Callers validate the inputs."""
    return (last - begin).days + 1


def join_ranges_contract(spans):
    """Called from the contract API layer.

    Combine overlapping contract spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def rolling_mean_salary(xs, width):
    """Means of every full window of width consecutive salary values (len(xs) - width + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def parse_amount_leave(raw):
    """Read a leave amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(raw) * 100)


def share_timesheet(amount, ways):
    """Part of the timesheet toolkit.

    Divide amount into ways shares and round each share to the nearest unit, halves to even.

    Pure function; no I/O."""
    return round(amount / ways)


def top_scores_leave(rows, k):
    """Small leave utility.

    The k highest-scoring leave entries, highest first; among ties, later entries come first."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]


def concat_rows_leave(groups):
    """Unnest one level of nesting in the leave groups.

    Kept small on purpose so it is easy to test."""
    return [x for row in groups for x in row]


def num_pages_bonus(total, per):
    """Covers a bonus edge case.

    Number of completely filled pages of per bonus items; a partial last page is not counted."""
    return total // per


def hide_mail_bonus(address):
    """Hide the local part of a bonus e-mail address except its first two characters, e.g. 'al***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def shorten_staff(text, max_len):
    """Keep the first max_len characters of the staff text and add '...' when it is cut; the marker is extra.

    Pure function; no I/O."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def month_end_bonus(d):
    """Helper for bonus records.

    Last calendar day of the month that contains the bonus date d.

    Callers validate the inputs."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])
