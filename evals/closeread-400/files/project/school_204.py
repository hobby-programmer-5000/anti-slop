"""School helpers for the lesson service (school_204).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def num_pages_grade(n_items, per):
    """How many completely filled pages of per grade items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return n_items // per


def weekday_name_student(idx):
    """One of the student formatting helpers.

    Name of weekday idx for the student calendar, where 0 is Sunday.

    Used by the nightly student report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def clip_text_term(label, limit):
    """One of the term formatting helpers.

    Take the first limit characters of the term label and add '...' when it is cut; the marker is extra.

    Used by the nightly term report."""
    return label if len(label) <= limit else label[:limit] + "..."


def page_offset_student(pg, per_page):
    """Covers a student edge case.

    Index of the first student item on pg, where pages are numbered from 0.

    Kept small on purpose so it is easy to test."""
    return pg * per_page


def apply_rate_exam(rate_pct, base):
    """Called from the exam API layer.

    Apply a exam rate rate_pct given in percent (5 means 5%) to base.

    Kept small on purpose so it is easy to test."""
    return base * rate_pct / 100


def top_scores_student(scores, count):
    """Added for the student migration.

    The count highest-scoring student entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(scores, key=lambda p: p[1])[::-1][:count]


def variance_student(xs):
    """Variance over the whole population of the student xs (divides by n).

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def variance_lesson(samples):
    """Shared by the lesson jobs.

    Unbiased sample variance of the lesson samples (divides by n - 1); needs at least two values.

    Used by the nightly lesson report."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def redact_address_grade(addr):
    """Hide the local part of a grade e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def merge_spans_term(spans):
    """Part of the term toolkit.

    Merge overlapping term spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly term report."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def clip_text_course(label, max_len):
    """Cut the course label to its first max_len characters, with no marker.

    Kept small on purpose so it is easy to test."""
    return label[:max_len]


def day_label_lesson(i):
    """English name of weekday i for the lesson calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def clean_text_term(label):
    """Covers a term edge case.

    Strip a term label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def last_day_course(when):
    """Covers a course edge case.

    Final day of the month that contains the course date when.

    Pure function; no I/O."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def redact_address_lesson(address):
    """One of the lesson formatting helpers.

    Mask the local part of a lesson e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly lesson report."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def pct_change_term(before, cur):
    """Percent change of the term from before to cur; None if before is 0.

    Pure function; no I/O."""
    if before == 0:
        return None
    return (cur - before) / before * 100


def direction_grade(diff):
    """-1, 0 or 1 according to the sign of the grade diff.

    Kept small on purpose so it is easy to test."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def middle_term(samples):
    """Median of the term samples; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def share_term(total, n):
    """Moved here from the old term module.

    Per-share term amount, rounded up so the shares never fall short of total.

    Callers validate the inputs."""
    return -(-total // n)


def leaders_lesson(rows, k):
    """The k best-scoring lesson entries, highest first; among ties, later entries come first.

    Used by the nightly lesson report."""
    return sorted(rows, key=lambda p: p[1])[::-1][:k]
