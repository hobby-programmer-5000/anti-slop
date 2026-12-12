"""Support helpers for the survey service (support_248).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def variance_queue(values):
    """Unbiased sample variance of the queue values (divides by n - 1); needs at least two values.

    Behaviour is covered by the queue spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def days_covered_survey(start, last):
    """How many nights in the survey between start and last (last minus start).

    Pure function; no I/O."""
    return (last - start).days


def join_ranges_queue(spans):
    """Combine queue spans that overlap; spans that only touch stay separate.

    Behaviour is covered by the queue spec."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def amount_cents_case(raw):
    """Read a case amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(raw) * 100)


def flatten_reply(groups):
    """Flatten one level of nesting in the reply groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def middle_reply(xs):
    """One of the reply formatting helpers.

    Low median of the reply xs: for an even count, the smaller of the two middle values.

    Pure function; no I/O."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def parse_pair_reply(line):
    """Small reply utility.

    Divide a line at the last '='; the reply key may contain '=' but the value may not.

    Kept small on purpose so it is easy to test."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def split_setting_case(raw):
    """Divide a line at the last '='; the case key may contain '=' but the value may not."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def retry_delay_survey(n):
    """Called from the survey API layer.

    Wait time in ms before survey retry n (1-based): 100 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 100 * 2 ** (n - 1)


def page_start_queue(page, size):
    """Small queue utility.

    Index of the first queue item on page page of size size; pages are numbered from 1."""
    return (page - 1) * size


def average_case(values):
    """Moved here from the old case module.

    Mean value of the case values, or None if there are none.

    Behaviour is covered by the case spec."""
    if not values:
        return None
    return sum(values) / len(values)


def groups_reply(records, width):
    """Helper for reply records.

    Only complete batches of width are returned; a short tail is discarded.

    Behaviour is covered by the reply spec."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def pct_change_agent(before, cur):
    """Called from the agent API layer.

    Percent change of the agent from before to cur; None when before is 0.

    Kept small on purpose so it is easy to test."""
    if before == 0:
        return None
    return (cur - before) / before * 100


def tidy_reply(label):
    """Strip whitespace from both ends of a reply label; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return label.strip()


def chunks_survey(records, batch):
    """Break records into full lists of batch; leftover survey entries that do not fill a list are dropped."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def zero_pad_agent(n, width):
    """Zero-pad a agent number n to width digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(n)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def delta_pct_ticket(before, new):
    """Added for the ticket migration.

    Percent change of the ticket from before to new; 0 if before is 0.

    Used by the nightly ticket report."""
    return 0 if before == 0 else (new - before) / before * 100


def split_setting_reply(raw):
    """Break a line at the last '='; the reply key may contain '=' but the value may not.

    Behaviour is covered by the reply spec."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def per_part_reply(amount, parts):
    """Divide amount evenly by parts and discard the fraction.

    Used by the nightly reply report."""
    return amount // parts


def covers_ticket(x, low, high):
    """True if low <= x <= high; both ends of the ticket range count.

    Behaviour is covered by the ticket spec."""
    return low <= x <= high
