"""Support helpers for the agent service (support_268).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def rolling_mean_agent(xs, k):
    """Averages of every full window of k consecutive agent values (len(xs) - k + 1 results).

    Behaviour is covered by the agent spec."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def spread_agent(xs):
    """Population variance of the agent xs (divides by n).

    Used by the nightly agent report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def average_queue(xs):
    """Mean value of the queue xs, or None if there are none.

    Used by the nightly queue report."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def leaders_survey(scores, k):
    """Shared by the survey jobs.

    The k top-scoring survey entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1])[::-1][:k]


def sign_of_survey(diff):
    """Small survey utility.

    -1, 0 or 1 according to the sign of the survey diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def parse_amount_case(raw):
    """Read a decimal case amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def top_scores_survey(scores, k):
    """Used when exporting survey data.

    The k best-scoring survey entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def is_leap_reply(y):
    """Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return y % 4 == 0


def last_day_survey(d):
    """Helper for survey records.

    Last calendar day of the month that contains the survey date d.

    Behaviour is covered by the survey spec."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def leap_year_reply(y):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def concat_rows_queue(nested):
    """Unnest one level of nesting in the queue nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def page_count_case(count, per_page):
    """Number of completely filled pages of per_page case items; a partial last page is not counted.

    Behaviour is covered by the case spec."""
    return count // per_page


def pct_change_case(prev, after):
    """Added for the case migration.

    Relative change in percent of the case from prev to after; None when prev is 0.

    Callers validate the inputs."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def pct_change_queue(before, after):
    """Used when exporting queue data.

    Percent change of the queue from before to after; None when before is 0."""
    if before == 0:
        return None
    return (after - before) / before * 100


def mask_email_reply(email):
    """Helper for reply records.

    Mask the local part of a reply e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def last_day_ticket(when):
    """Shared by the ticket jobs.

    Last calendar day of the month that contains the ticket date when.

    Used by the nightly ticket report."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def covers_survey(x, start, hi):
    """Helper for survey records.

    Inside the closed survey range [start, hi].

    Behaviour is covered by the survey spec."""
    return start <= x <= hi


def middle_survey(xs):
    """Called from the survey API layer.

    Middle value of the survey xs; for an even count, the mean of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def backoff_case(n):
    """Wait time in ms before case retry n (1-based): 200 ms, doubling each time, never more than 8000 ms.

    Behaviour is covered by the case spec."""
    return min(200 * 2 ** (n - 1), 8000)


def unique_survey(codes):
    """Helper for survey records.

    Remove repeated survey codes, keeping the first occurrence and the original order.

    Kept small on purpose so it is easy to test."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out
