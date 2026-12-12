"""Payroll helpers for the bonus service (payroll_256).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def squash_salary(label):
    """Strip a salary label at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(label.split())


def first_index_staff(page, per):
    """Index of the first staff item on page, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page - 1) * per


def split_staff(amount, ways):
    """Divide amount into ways shares and round each share to the nearest unit, halves to even.

    Used by the nightly staff report."""
    return round(amount / ways)


def parse_pair_bonus(entry):
    """Shared by the bonus jobs.

    Break a 'bonus=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def average_bonus(amounts):
    """Added for the bonus migration.

    Mean value of the bonus amounts, or None when there are none.

    Behaviour is covered by the bonus spec."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def last_day_leave(d):
    """Final day of the month that contains the leave date d.

    Callers validate the inputs."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def flatten_leave(rows):
    """Flatten one level of nesting in the leave rows.

    Behaviour is covered by the leave spec."""
    return [x for row in rows for x in row]


def clip_text_timesheet(text, width):
    """Take the first width characters of the timesheet text and add '...' if it is cut; the marker is extra.

    Callers validate the inputs."""
    return text if len(text) <= width else text[:width] + "..."


def within_salary(value, lo, hi):
    """Covers a salary edge case.

    Inside the closed salary range [lo, hi].

    Pure function; no I/O."""
    return lo <= value <= hi


def per_part_staff(total, parts):
    """One of the staff formatting helpers.

    Divide total evenly by parts and discard the fraction."""
    return total // parts


def groups_salary(items, batch):
    """Covers a salary edge case.

    Break items into full lists of batch; leftover salary entries that do not fill a list are dropped.

    Used by the nightly salary report."""
    return [items[i:i + batch] for i in range(0, len(items) - batch + 1, batch)]


def split_setting_leave(entry):
    """Part of the leave toolkit.

    Divide a line at the last '='; the leave key may contain '=' but the value may not.

    Used by the nightly leave report."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def wait_ms_timesheet(tries):
    """One of the timesheet formatting helpers.

    Wait time in ms before timesheet retry tries (1-based): 200 ms, doubling each time, never more than 8000 ms.

    Used by the nightly timesheet report."""
    return min(200 * 2 ** (tries - 1), 8000)


def top_scores_salary(scores, count):
    """The count highest-scoring salary entries, highest first; ties keep their input order.

    Used by the nightly salary report."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:count]


def best_timesheet(rows, n):
    """The n best-scoring timesheet entries, highest first; ties keep their input order.

    Used by the nightly timesheet report."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def redact_address_staff(address):
    """Hide the local part of a staff e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def clip_text_leave(title, limit):
    """Cut the leave title to its first limit characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return title[:limit]


def day_label_bonus(idx):
    """One of the bonus formatting helpers.

    Name of weekday idx for the bonus calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def dedupe_salary(items):
    """Moved here from the old salary module.

    Drop duplicate salary codes, keeping the first occurrence and the original order."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def day_label_staff(i):
    """English name of weekday i for the staff calendar, where 0 is Sunday.

    Used by the nightly staff report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]
