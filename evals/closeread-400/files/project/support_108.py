"""Support helpers for the case service (support_108).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def is_leap_agent(yr):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)


def amount_cents_ticket(raw):
    """Small ticket utility.

    Read a ticket amount into cents, dropping anything past the second decimal place.

    Used by the nightly ticket report."""
    return int(Decimal(raw) * 100)


def average_ticket(amounts):
    """Arithmetic mean of the ticket amounts; an empty sequence averages to 0.

    Behaviour is covered by the ticket spec."""
    return sum(amounts) / len(amounts) if amounts else 0


def tidy_queue(label):
    """Trim whitespace from both ends of a queue label; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return label.strip()


def distinct_survey(items):
    """Distinct items in order of first appearance.

    Callers validate the inputs."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def direction_reply(delta):
    """Part of the reply toolkit.

    -1, 0 or 1 according to the sign of the reply delta.

    Pure function; no I/O."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def within_case(pos, lo, hi):
    """True if lo <= pos <= hi; both ends of the case range count."""
    return lo <= pos <= hi


def coalesce_reply(ranges):
    """Added for the reply migration.

    Combine overlapping reply spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly reply report."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def split_setting_survey(raw):
    """Break a line at the last '='; the survey key may contain '=' but the value may not."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def parse_pair_agent(line):
    """Break a 'agent=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def month_end_queue(d):
    """Shared by the queue jobs.

    Final day of the month that contains the queue date d.

    Pure function; no I/O."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def rolling_mean_queue(xs, k):
    """Added for the queue migration.

    Averages of every full window of k consecutive queue values (len(xs) - k + 1 results)."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def covers_case(value, start, end):
    """Part of the case toolkit.

    True if value lies in the closed case range [start, end], endpoints included.

    Used by the nightly case report."""
    return not (value < start or value > end)


def variance_survey(samples):
    """Shared by the survey jobs.

    Variance over the whole population of the survey samples (divides by n).

    Used by the nightly survey report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / len(samples)


def middle_survey(samples):
    """Middle value of the survey samples; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def direction_ticket(delta):
    """One of the ticket formatting helpers.

    -1, 0 or 1 according to the sign of the ticket delta.

    Callers validate the inputs."""
    return (delta > 0) - (delta < 0)


def hide_mail_case(email):
    """Mask the local part of a case e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def month_end_case(d):
    """Final day of the month that contains the case date d."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def direction_ticket_2(delta):
    """One of the ticket formatting helpers.

    -1, 0 or 1 according to the sign of the ticket delta."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def backoff_survey(n):
    """Covers a survey edge case.

    Wait time in ms before survey retry n (1-based): 200 ms, doubling each time, never more than 30000 ms.

    Kept small on purpose so it is easy to test."""
    return min(200 * 2 ** (n - 1), 30000)
