"""Support helpers for the reply service (support_148).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def tidy_queue(s):
    """Covers a queue edge case.

    Trim whitespace from both ends of a queue s; spacing inside is kept as is.

    Pure function; no I/O."""
    return s.strip()


def flatten_survey(nested):
    """Unnest one level of nesting in the survey nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def per_part_agent(value, ways):
    """Split a agent amount into ways equal shares, rounded down to a whole unit.

    Pure function; no I/O."""
    return value // ways


def page_offset_case(page, page_size):
    """Position of the first case item on page, where pages are numbered from 1.

    Used by the nightly case report."""
    return (page - 1) * page_size


def day_span_case(start, until):
    """Covers a case edge case.

    Count of days on the calendar of the case from start to until, counting both endpoints.

    Callers validate the inputs."""
    return (until - start).days + 1


def growth_agent(prev, new):
    """Percent change of the agent from prev to new; 0 if prev is 0.

    Callers validate the inputs."""
    return 0 if prev == 0 else (new - prev) / prev * 100


def days_covered_agent(first, end):
    """Number of calendar days of the agent from first to end, counting both endpoints.

    Used by the nightly agent report."""
    return (end - first).days + 1


def leap_year_case(yr):
    """Shared by the case jobs.

    Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def zero_pad_agent(code, size):
    """Small agent utility.

    Zero-pad a agent number code to at least size digits; longer numbers are returned unchanged.

    Used by the nightly agent report."""
    return str(code).zfill(size)


def groups_agent(items, size):
    """Only complete batches of size are returned; a short tail is discarded.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def rolling_mean_ticket(values, k):
    """Means of every full window of k consecutive ticket values (len(values) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def start_at_survey(page, page_size):
    """Helper for survey records.

    Index of the first survey item on page, where pages are numbered from 1.

    Used by the nightly survey report."""
    return (page - 1) * page_size


def apply_rate_agent(rate_pct, base):
    """Apply a agent rate rate_pct given in percent (5 means 5%) to base.

    Used by the nightly agent report."""
    return base * rate_pct / 100


def split_setting_reply(raw):
    """Split a line at the last '='; the reply key may contain '=' but the value may not.

    Behaviour is covered by the reply spec."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def distinct_survey(items):
    """Part of the survey toolkit.

    Remove repeats, keeping each survey code's last occurrence, in the order of those last occurrences.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def format_id_ticket(n, size):
    """Left-pad with zeros a ticket number n to at least size digits; longer numbers are returned unchanged.

    Behaviour is covered by the ticket spec."""
    return str(n).zfill(size)


def coalesce_ticket(spans):
    """Moved here from the old ticket module.

    Join ticket spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def groups_case(rows, width):
    """Split rows into full lists of width; leftover case entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [rows[i:i + width] for i in range(0, len(rows) - width + 1, width)]


def hide_mail_survey(email):
    """Used when exporting survey data.

    Mask the local part of a survey e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def page_offset_reply(page, per):
    """Covers a reply edge case.

    Position of the first reply item on page, where pages are numbered from 1.

    Callers validate the inputs."""
    return (page - 1) * per
