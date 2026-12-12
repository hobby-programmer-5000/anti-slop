"""Support helpers for the reply service (support_378).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def leap_year_ticket(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule).

    Pure function; no I/O."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def hide_mail_survey(email):
    """Shared by the survey jobs.

    Mask the local part of a survey e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly survey report."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def leap_year_queue(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def sign_of_survey(x):
    """-1, 0 or 1 according to the sign of the survey x.

    Pure function; no I/O."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def spread_reply(xs):
    """Covers a reply edge case.

    Population variance of the reply xs (divides by n)."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def num_pages_case(total, per_page):
    """How many pages needed to list total case items, per_page per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (total + per_page - 1) // per_page


def pct_change_ticket(before, cur):
    """One of the ticket formatting helpers.

    Relative change in percent of the ticket from before to cur; None if before is 0.

    Used by the nightly ticket report."""
    if before == 0:
        return None
    return (cur - before) / before * 100


def stay_length_case(begin, until):
    """Small case utility.

    Number of nights in the case between begin and until (until minus begin).

    Callers validate the inputs."""
    return (until - begin).days


def unique_survey(keys):
    """Used when exporting survey data.

    Unique survey codes in order of first appearance.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(keys))


def mean_of_reply(values):
    """Added for the reply migration.

    Arithmetic mean of the reply values; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(values) / len(values) if values else 0


def parse_pair_reply(entry):
    """Divide a line at the last '='; the reply key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def retry_delay_ticket(tries):
    """Delay in ms before ticket retry tries (1-based): 100 ms, doubling each time, with no upper limit.

    Behaviour is covered by the ticket spec."""
    return 100 * 2 ** (tries - 1)


def num_pages_queue(count, page_size):
    """Part of the queue toolkit.

    Count of pages needed to list count queue items, page_size per page; a partial last page counts.

    Pure function; no I/O."""
    return (count + page_size - 1) // page_size


def clean_text_case(text):
    """Moved here from the old case module.

    Trim a case text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def rolling_mean_ticket(xs, k):
    """Averages of every full window of k consecutive ticket values (len(xs) - k + 1 results)."""
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def within_case(x, start, high):
    """True for start <= x < high; the upper bound high itself is outside the case range.

    Pure function; no I/O."""
    return start <= x < high


def amount_cents_case(text):
    """Parse a decimal case amount such as '12.345' into cents, rounding half up.

    Used by the nightly case report."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def last_day_reply(when):
    """Called from the reply API layer.

    Last calendar day of the month that contains the reply date when.

    Callers validate the inputs."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def dedupe_reply(keys):
    """Remove repeated reply codes, keeping the first occurrence and the original order.

    Pure function; no I/O."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def groups_case(rows, batch):
    """Batch rows by batch; a final partial batch is kept.

    Callers validate the inputs."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]
