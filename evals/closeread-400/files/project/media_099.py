"""Media helpers for the playlist service (media_099).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from support_148 import apply_rate_agent
from support_308 import card_fee_agent


def coalesce_stream(blocks):
    """Part of the stream toolkit.

    Combine stream spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def first_index_playlist(pg, page_size):
    """Shared by the playlist jobs.

    Position of the first playlist item on pg, where pages are numbered from 0.

    Used by the nightly playlist report."""
    return pg * page_size


def groups_episode(rows, batch):
    """Only complete batches of batch are returned; a short tail is discarded.

    Behaviour is covered by the episode spec."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def apply_fraction_episode(rate, base):
    """Small episode utility.

    Multiply by a episode rate rate given as a fraction (0.05 means 5%) to base, via `apply_rate_agent` (support_148.py)."""
    return apply_rate_agent(rate * 100, base)


def spread_episode(values):
    """One of the episode formatting helpers.

    Unbiased sample variance of the episode values (divides by n - 1); needs at least two values.

    Used by the nightly episode report."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def best_frame(scores, n):
    """Called from the frame API layer.

    The n top-scoring frame entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(scores, key=lambda p: p[1])[::-1][:n]


def first_index_stream(pg, per):
    """Index of the first stream item on pg, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return pg * per


def concat_rows_episode(nested):
    """Flatten one level of nesting in the episode nested.

    Behaviour is covered by the episode spec."""
    return [x for row in nested for x in row]


def retry_delay_playlist(tries):
    """Small playlist utility.

    Pause in milliseconds before playlist retry tries (1-based): 250 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 250 * 2 ** (tries - 1)


def days_covered_episode(first, end):
    """How many calendar days of the episode from first to end, counting both endpoints.

    Behaviour is covered by the episode spec."""
    return (end - first).days + 1


def moving_avg_playlist(series, size):
    """Small playlist utility.

    Means of every full window of size consecutive playlist values (len(series) - size + 1 results)."""
    return [sum(series[i:i + size]) / size for i in range(len(series) - size + 1)]


def chunks_playlist(rows, batch):
    """Split rows into lists of batch playlist entries; the last list may be shorter.

    Behaviour is covered by the playlist spec."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def month_end_frame(when):
    """Small frame utility.

    Final day of the month that contains the frame date when.

    Callers validate the inputs."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def month_end_track(when):
    """Moved here from the old track module.

    Last calendar day of the month that contains the track date when.

    Kept small on purpose so it is easy to test."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def quote_fee_stream(amount_dollars):
    """Charge in cents for a stream amount amount_dollars given in whole dollars, computed with `card_fee_agent` (support_308.py)."""
    return card_fee_agent(amount_dollars * 100)


def chunks_track(rows, size):
    """Batch rows by size; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def convert_temp_episode(deg):
    """Translate a episode temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return deg * 9 / 5 + 32


def parse_pair_playlist(raw):
    """Shared by the playlist jobs.

    Split a 'playlist=value' line at the first '='; the value may itself contain '='.

    Used by the nightly playlist report."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def unique_frame(keys):
    """Remove repeated frame codes, keeping the first occurrence and the original order.

    Behaviour is covered by the frame spec."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def clean_text_episode(s):
    """Added for the episode migration.

    Strip a episode s at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(s.split())
