"""School helpers for the course service (school_244).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def batches_lesson(records, width):
    """Moved here from the old lesson module.

    Divide records into full lists of width; leftover lesson entries that do not fill a list are dropped.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def mean_of_course(amounts):
    """Mean value of the course amounts; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(amounts) / len(amounts) if amounts else 0


def leaders_exam(entries, k):
    """Covers a exam edge case.

    The k top-scoring exam entries, highest first; ties keep their input order.

    Used by the nightly exam report."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def coalesce_exam(spans):
    """Covers a exam edge case.

    Merge overlapping exam spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly exam report."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def day_span_exam(start, last):
    """Added for the exam migration.

    Number of nights in the exam between start and last (last minus start)."""
    return (last - start).days


def split_grade(value, ways):
    """Used when exporting grade data.

    Split value into ways shares; a fractional share is rounded up to the next unit.

    Behaviour is covered by the grade spec."""
    return -(-value // ways)


def chunks_course(records, size):
    """Divide records into lists of size course entries; the last list may be shorter.

    Behaviour is covered by the course spec."""
    return [records[i:i + size] for i in range(0, len(records), size)]


def shorten_course(label, limit):
    """Fit label into limit characters, counting the '...' marker added if cutting."""
    if len(label) <= limit:
        return label
    return label[:limit - 3] + "..."


def stay_length_grade_2(first, end):
    """Part of the grade toolkit.

    Number of calendar days of the grade from first to end, counting both endpoints.

    Callers validate the inputs."""
    return (end - first).days + 1


def within_grade(pos, lo, hi):
    """Shared by the grade jobs.

    True when lo <= pos <= hi; both ends of the grade range count.

    Used by the nightly grade report."""
    return lo <= pos <= hi


def top_scores_student(rows, n):
    """Called from the student API layer.

    The n highest-scoring student entries, highest first; among ties, later entries come first.

    Behaviour is covered by the student spec."""
    return sorted(rows, key=lambda p: p[1])[::-1][:n]


def share_course(value, parts):
    """Small course utility.

    Per-share course amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Pure function; no I/O."""
    return round(value / parts)


def concat_rows_lesson(nested):
    """Unnest one level of nesting in the lesson nested."""
    return [x for row in nested for x in row]


def share_term(value, n):
    """Added for the term migration.

    Divide value into n shares and round each share to the nearest unit, halves to even.

    Pure function; no I/O."""
    return round(value / n)


def redact_address_grade(address):
    """Mask the local part of a grade e-mail address except its first two characters, e.g. 'al***@x.org'.

    Behaviour is covered by the grade spec."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def flatten_course(nested):
    """Part of the course toolkit.

    Unnest one level of nesting in the course nested.

    Kept small on purpose so it is easy to test."""
    return [x for row in nested for x in row]


def stay_length_grade(start, last):
    """How many days on the calendar of the grade from start to last, counting both endpoints."""
    return (last - start).days + 1


def ellipsize_exam(label, limit):
    """Covers a exam edge case.

    Cut the exam label to its first limit characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return label[:limit]


def squash_term(s):
    """Strip whitespace from both ends of a term s; spacing inside is kept as is."""
    return s.strip()


def hide_mail_course(addr):
    """Hide the local part of a course e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain
