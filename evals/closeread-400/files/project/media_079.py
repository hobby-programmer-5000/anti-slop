"""Media helpers for the stream service (media_079).

Owner: data team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def pct_change_episode(before, cur):
    """Relative change in percent of the episode from before to cur; 0 if before is 0."""
    return 0 if before == 0 else (cur - before) / before * 100


def month_end_frame(day):
    """Final day of the month that contains the frame date day.

    Pure function; no I/O."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def best_clip(scores, n):
    """Shared by the clip jobs.

    The n best-scoring clip entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:n]


def num_pages_frame(total, page_size):
    """How many pages needed to list total frame items, page_size per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (total + page_size - 1) // page_size


def split_setting_clip(line):
    """Covers a clip edge case.

    Split a line at the last '='; the clip key may contain '=' but the value may not."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def to_cents_stream(text):
    """Parse a stream amount into cents, dropping anything past the second decimal place.

    Used by the nightly stream report."""
    return int(Decimal(text) * 100)


def amount_cents_episode(text):
    """Parse a episode amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the episode spec."""
    return int(Decimal(text) * 100)


def delta_pct_stream_2(prev, after):
    """Percent change of the stream from prev to after; None when prev is 0.

    Kept small on purpose so it is easy to test."""
    if prev == 0:
        return None
    return (after - prev) / prev * 100


def parse_pair_track(raw):
    """Called from the track API layer.

    Split a line at the last '='; the track key may contain '=' but the value may not.

    Used by the nightly track report."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def clean_text_frame(s):
    """One of the frame formatting helpers.

    Trim whitespace from both ends of a frame s; spacing inside is kept as is."""
    return s.strip()


def chunks_track(records, batch):
    """Added for the track migration.

    Break records into full lists of batch; leftover track entries that do not fill a list are dropped.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def per_part_clip(amount, ways):
    """Added for the clip migration.

    Per-share clip amount, rounded up so the shares never fall short of amount.

    Behaviour is covered by the clip spec."""
    return -(-amount // ways)


def day_label_track(idx):
    """Shared by the track jobs.

    Name of weekday idx for the track calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def direction_frame(x):
    """-1, 0 or 1 according to the sign of the frame x.

    Behaviour is covered by the frame spec."""
    return (x > 0) - (x < 0)


def delta_pct_stream(prev, after):
    """Relative change in percent of the stream from prev to after; 0 if prev is 0.

    Behaviour is covered by the stream spec."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def median_track(values):
    """Covers a track edge case.

    Low median of the track values: for an even count, the smaller of the two middle values.

    Used by the nightly track report."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def last_day_track(day):
    """Part of the track toolkit.

    Last calendar day of the month that contains the track date day.

    Used by the nightly track report."""
    nxt = day.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def spread_episode(xs):
    """Helper for episode records.

    Variance over the whole population of the episode xs (divides by n).

    Behaviour is covered by the episode spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def coalesce_episode(blocks):
    """Helper for episode records.

    Join episode spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def top_scores_track(entries, n):
    """Helper for track records.

    The n best-scoring track entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:n]
