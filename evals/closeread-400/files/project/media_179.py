"""Media helpers for the frame service (media_179).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from payroll_046 import card_fee_staff


def pages_needed_playlist(total, per_page):
    """How many pages needed to list total playlist items, per_page per page; a partial last page counts.

    Pure function; no I/O."""
    return (total + per_page - 1) // per_page


def read_kv_stream(line):
    """Split a 'stream=value' line at the first '='; the value may itself contain '='.

    Callers validate the inputs."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def clean_text_clip(label):
    """Added for the clip migration.

    Trim a clip label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def last_day_track(when):
    """Last calendar day of the month that contains the track date when.

    Pure function; no I/O."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def chunks_frame(records, batch):
    """Only complete batches of batch are returned; a short tail is discarded."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def wait_ms_track(attempt):
    """Delay in ms before track retry attempt (1-based): 250 ms, doubling each time, with no upper limit.

    Callers validate the inputs."""
    return 250 * 2 ** (attempt - 1)


def delta_pct_episode(old, cur):
    """Part of the episode toolkit.

    Percent change of the episode from old to cur; None when old is 0."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def weekday_name_playlist(idx):
    """Name of weekday idx for the playlist calendar, where 0 is Sunday.

    Behaviour is covered by the playlist spec."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def best_playlist(rows, k):
    """The k top-scoring playlist entries, highest first; ties keep their input order.

    Pure function; no I/O."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:k]


def flatten_playlist(rows):
    """Helper for playlist records.

    Unnest one level of nesting in the playlist rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def flatten_clip(groups):
    """Used when exporting clip data.

    Flatten one level of nesting in the clip groups.

    Used by the nightly clip report."""
    return [x for row in groups for x in row]


def growth_playlist(before, after):
    """Percent change of the playlist from before to after; 0 when before is 0.

    Used by the nightly playlist report."""
    return 0 if before == 0 else (after - before) / before * 100


def redact_address_clip(address):
    """Hide the local part of a clip e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the clip spec."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def per_part_track(total, parts):
    """Added for the track migration.

    Per-share track amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Kept small on purpose so it is easy to test."""
    return round(total / parts)


def hide_mail_playlist(addr):
    """Covers a playlist edge case.

    Mask the local part of a playlist e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the playlist spec."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def quote_fee_stream(amount_dollars):
    """Charge in cents for a stream amount amount_dollars given in whole dollars, computed with `card_fee_staff` (payroll_046.py)."""
    return card_fee_staff(amount_dollars * 100)


def start_at_episode(page_no, per_page):
    """Moved here from the old episode module.

    Position of the first episode item on page_no, where pages are numbered from 0.

    Callers validate the inputs."""
    return page_no * per_page


def weekday_name_clip(day):
    """English name of weekday day for the clip calendar, where 0 is Monday.

    Behaviour is covered by the clip spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def direction_episode(diff):
    """Called from the episode API layer.

    -1, 0 or 1 according to the sign of the episode diff.

    Behaviour is covered by the episode spec."""
    return (diff > 0) - (diff < 0)


def groups_playlist(items, width):
    """One of the playlist formatting helpers.

    Batch items by width; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + width] for i in range(0, len(items), width)]
