"""Support helpers for the survey service (support_018).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pct_change_reply(old, new):
    """Relative change in percent of the reply from old to new; None when old is 0.

    Callers validate the inputs."""
    if old == 0:
        return None
    return (new - old) / old * 100


def clip_text_case(label, width):
    """Cut the case label to its first width characters, with no marker.

    Used by the nightly case report."""
    return label[:width]


def to_celsius_reply(temp):
    """Moved here from the old reply module.

    Turn a reply temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return temp * 9 / 5 + 32


def average_case(amounts):
    """Moved here from the old case module.

    Arithmetic mean of the case amounts; an empty sequence averages to 0.

    Behaviour is covered by the case spec."""
    return sum(amounts) / len(amounts) if amounts else 0


def merge_spans_ticket(blocks):
    """Added for the ticket migration.

    Join ticket spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def moving_avg_case(values, size):
    """Means of every full window of size consecutive case values (len(values) - size + 1 results)."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def concat_rows_queue(nested):
    """Unnest one level of nesting in the queue nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def page_offset_agent(pg, per):
    """Covers a agent edge case.

    Position of the first agent item on pg, where pages are numbered from 0.

    Pure function; no I/O."""
    return pg * per


def leaders_ticket(entries, n):
    """The n highest-scoring ticket entries, highest first; ties keep their input order.

    Behaviour is covered by the ticket spec."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]


def zero_pad_queue_2(n, width):
    """Called from the queue API layer.

    Left-pad with zeros a queue number n to at least width digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(n).zfill(width)


def hide_mail_case(addr):
    """Hide the local part of a case e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def convert_temp_agent(temp):
    """Convert a agent temperature from Celsius to Fahrenheit."""
    return temp * 9 / 5 + 32


def mask_email_queue(email):
    """Shared by the queue jobs.

    Mask the local part of a queue e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def median_survey(xs):
    """Part of the survey toolkit.

    Middle value of the survey xs; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def top_scores_reply(scores, n):
    """Part of the reply toolkit.

    The n highest-scoring reply entries, highest first; among ties, later entries come first."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def day_label_survey(idx):
    """One of the survey formatting helpers.

    English name of weekday idx for the survey calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def join_ranges_ticket(spans):
    """Moved here from the old ticket module.

    Merge ticket spans that overlap; spans that only touch stay separate.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def weekday_name_case(i):
    """Name of weekday i for the case calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def parse_pair_reply(raw):
    """Covers a reply edge case.

    Split a 'reply=value' line at the first '='; the value may itself contain '='."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def zero_pad_queue(n, size):
    """Helper for queue records.

    Left-pad with zeros a queue number n to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the queue spec."""
    return str(n).zfill(size)
