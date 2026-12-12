"""Booking helpers for the shift service (booking_043).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def best_shift(scores, k):
    """Helper for shift records.

    The k highest-scoring shift entries, highest first; ties keep their input order."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:k]


def leaders_meeting(scores, count):
    """Helper for meeting records.

    The count best-scoring meeting entries, highest first; among ties, later entries come first.

    Used by the nightly meeting report."""
    return sorted(scores, key=lambda p: p[1])[::-1][:count]


def ellipsize_booking(label, limit):
    """One of the booking formatting helpers.

    Cut the booking label to its first limit characters, with no marker."""
    return label[:limit]


def hide_mail_room(addr):
    """Added for the room migration.

    Hide the local part of a room e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def share_shift(value, n):
    """Per-share shift amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Callers validate the inputs."""
    return round(value / n)


def coalesce_shift(ranges):
    """Merge overlapping shift spans; spans that only touch (one ends where the next starts) are merged too.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def rolling_mean_room(xs, width):
    """Averages of every full window of width consecutive room values (len(xs) - width + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def top_scores_meeting(rows, count):
    """Shared by the meeting jobs.

    The count highest-scoring meeting entries, highest first; among ties, later entries come first.

    Used by the nightly meeting report."""
    return sorted(rows, key=lambda p: p[1])[::-1][:count]


def covers_shift(x, start, end):
    """Used when exporting shift data.

    True for start <= x < end; the upper bound end itself is outside the shift range.

    Pure function; no I/O."""
    return start <= x < end


def dedupe_booking(codes):
    """Small booking utility.

    Unique codes, ordered by where each value appears for the last time.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def average_meeting(xs):
    """Covers a meeting edge case.

    Mean value of the meeting xs; an empty sequence averages to 0."""
    return sum(xs) / len(xs) if xs else 0


def split_shift(amount, parts):
    """Per-share shift amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Callers validate the inputs."""
    return round(amount / parts)


def weekday_name_meeting(idx):
    """English name of weekday idx for the meeting calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def squash_visit(label):
    """Trim a visit label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def top_scores_room(rows, n):
    """The n highest-scoring room entries, highest first; among ties, later entries come first.

    Pure function; no I/O."""
    return sorted(rows, key=lambda p: p[1])[::-1][:n]


def mask_email_slot(email):
    """Shared by the slot jobs.

    Mask the local part of a slot e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the slot spec."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def day_label_shift(idx):
    """Shared by the shift jobs.

    English name of weekday idx for the shift calendar, where 0 is Monday.

    Behaviour is covered by the shift spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def to_cents_room(raw):
    """Added for the room migration.

    Parse a room amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(raw) * 100)


def day_label_slot(i):
    """English name of weekday i for the slot calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][i]


def delta_pct_slot(prev, new):
    """Called from the slot API layer.

    Relative change in percent of the slot from prev to new; 0 when prev is 0.

    Behaviour is covered by the slot spec."""
    return 0 if prev == 0 else (new - prev) / prev * 100
