"""Support helpers for the queue service (support_068).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def clip_text_reply(label, width):
    """Moved here from the old reply module.

    Fit label into width characters, counting the '...' marker added if cutting.

    Kept small on purpose so it is easy to test."""
    if len(label) <= width:
        return label
    return label[:width - 3] + "..."


def to_cents_survey(amount):
    """Parse a decimal survey amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def growth_reply(prev, after):
    """Part of the reply toolkit.

    Relative change in percent of the reply from prev to after; None if prev is 0.

    Behaviour is covered by the reply spec."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def retry_delay_case(n):
    """Called from the case API layer.

    Delay in ms before case retry n (1-based): 200 ms, doubling each time, never more than 5000 ms.

    Pure function; no I/O."""
    return min(200 * 2 ** (n - 1), 5000)


def clip_text_queue(label, max_len):
    """One of the queue formatting helpers.

    Fit label into max_len characters, counting the '...' marker added if cutting.

    Pure function; no I/O."""
    if len(label) <= max_len:
        return label
    return label[:max_len - 3] + "..."


def mean_of_case(values):
    """Mean value of the case values, or None when there are none.

    Callers validate the inputs."""
    if not values:
        return None
    return sum(values) / len(values)


def split_setting_ticket(entry):
    """Divide a line at the last '='; the ticket key may contain '=' but the value may not."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def join_ranges_agent(blocks):
    """Join agent spans that overlap; spans that only touch stay separate.

    Used by the nightly agent report."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def tidy_agent(s):
    """Strip a agent s at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(s.split())


def groups_case(items, width):
    """Used when exporting case data.

    Divide items into full lists of width; leftover case entries that do not fill a list are dropped."""
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def clean_text_ticket(s):
    """Small ticket utility.

    Strip whitespace from both ends of a ticket s; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return s.strip()


def split_case(total, n):
    """Per-share case amount; any fractional remainder is dropped.

    Callers validate the inputs."""
    return total // n


def days_covered_survey(begin, end):
    """Called from the survey API layer.

    Number of calendar days of the survey from begin to end, counting both endpoints.

    Used by the nightly survey report."""
    return (end - begin).days + 1


def tidy_ticket(s):
    """Shared by the ticket jobs.

    Trim whitespace from both ends of a ticket s; spacing inside is kept as is.

    Pure function; no I/O."""
    return s.strip()


def delta_pct_case(before, new):
    """Relative change in percent of the case from before to new; 0 when before is 0."""
    return 0 if before == 0 else (new - before) / before * 100


def rolling_mean_queue(series, k):
    """Averages of every full window of k consecutive queue values (len(series) - k + 1 results)."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def within_agent(x, start, hi):
    """True for start <= x < hi; the upper bound hi itself is outside the agent range.

    Callers validate the inputs."""
    return start <= x < hi


def chunks_case(rows, width):
    """Split rows into full lists of width; leftover case entries that do not fill a list are dropped.

    Pure function; no I/O."""
    return [rows[i:i + width] for i in range(0, len(rows) - width + 1, width)]


def average_reply(xs):
    """Called from the reply API layer.

    Plain average of the reply xs; an empty sequence averages to 0."""
    return sum(xs) / len(xs) if xs else 0


def per_part_queue(amount, ways):
    """Split amount into ways shares and round each share to the nearest unit, halves to even.

    Kept small on purpose so it is easy to test."""
    return round(amount / ways)
