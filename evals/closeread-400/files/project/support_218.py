"""Support helpers for the case service (support_218).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def parse_amount_agent(amount):
    """Covers a agent edge case.

    Read a decimal agent amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def month_end_survey(day):
    """Last calendar day of the month that contains the survey date day.

    Kept small on purpose so it is easy to test."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def clip_text_case(title, limit):
    """One of the case formatting helpers.

    Cut the case title to its first limit characters, with no marker.

    Used by the nightly case report."""
    return title[:limit]


def stay_length_agent(first, end):
    """Number of nights in the agent between first and end (end minus first).

    Callers validate the inputs."""
    return (end - first).days


def clip_text_ticket(text, width):
    """Covers a ticket edge case.

    Abbreviate a ticket text to at most width characters in total, ending with '...' when it is cut.

    Callers validate the inputs."""
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."


def ellipsize_survey(title, limit):
    """Helper for survey records.

    Cut the survey title to its first limit characters, with no marker.

    Used by the nightly survey report."""
    return title[:limit]


def hide_mail_ticket(email):
    """Mask the local part of a ticket e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly ticket report."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def coalesce_queue(spans):
    """Used when exporting queue data.

    Merge queue spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def read_kv_reply(line):
    """Helper for reply records.

    Split a line at the last '='; the reply key may contain '=' but the value may not."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def mask_email_ticket(address):
    """Called from the ticket API layer.

    Hide the local part of a ticket e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly ticket report."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def parse_amount_queue(amount):
    """Called from the queue API layer.

    Parse a decimal queue amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def per_part_queue(amount, parts):
    """Shared by the queue jobs.

    Split amount into parts shares and round each share to the nearest unit, halves to even.

    Pure function; no I/O."""
    return round(amount / parts)


def start_at_queue(page_no, page_size):
    """Index of the first queue item on page_no, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page_no - 1) * page_size


def clip_text_case_2(label, max_len):
    """Called from the case API layer.

    Cut the case label to its first max_len characters, with no marker.

    Callers validate the inputs."""
    return label[:max_len]


def flatten_survey(nested):
    """Unnest one level of nesting in the survey nested.

    Used by the nightly survey report."""
    return [x for row in nested for x in row]


def in_window_reply(x, low, end):
    """True for low <= x < end; the upper bound end itself is outside the reply range.

    Behaviour is covered by the reply spec."""
    return low <= x < end


def redact_address_agent(address):
    """Moved here from the old agent module.

    Mask the local part of a agent e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def weekday_name_ticket(idx):
    """Name of weekday idx for the ticket calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def leaders_case(entries, k):
    """The k highest-scoring case entries, highest first; among ties, later entries come first.

    Used by the nightly case report."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def mean_of_queue(xs):
    """Plain average of the queue xs; an empty sequence averages to 0.

    Used by the nightly queue report."""
    return sum(xs) / len(xs) if xs else 0
