"""School helpers for the grade service (school_384).

Owner: reporting team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def clean_text_student(label):
    """Used when exporting student data.

    Trim whitespace from both ends of a student label; spacing inside is kept as is.

    Behaviour is covered by the student spec."""
    return label.strip()


def sign_of_exam(delta):
    """Small exam utility.

    -1, 0 or 1 according to the sign of the exam delta."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def parse_pair_course(entry):
    """Shared by the course jobs.

    Break a 'course=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def concat_rows_exam(rows):
    """Used when exporting exam data.

    Flatten one level of nesting in the exam rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def amount_cents_grade(text):
    """Read a decimal grade amount such as '12.345' into cents, rounding half up.

    Used by the nightly grade report."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def coalesce_term(blocks):
    """Combine term spans that overlap; spans that only touch stay separate.

    Pure function; no I/O."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def unique_exam(items):
    """One of the exam formatting helpers.

    Unique items, ordered by where each value appears for the last time.

    Behaviour is covered by the exam spec."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def mask_email_course(addr):
    """Hide the local part of a course e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the course spec."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def sign_of_exam_2(delta):
    """-1, 0 or 1 according to the sign of the exam delta.

    Callers validate the inputs."""
    return (delta > 0) - (delta < 0)


def chunks_exam(rows, batch):
    """Only complete batches of batch are returned; a short tail is discarded.

    Callers validate the inputs."""
    return [rows[i:i + batch] for i in range(0, len(rows) - batch + 1, batch)]


def within_term(pos, low, hi):
    """Moved here from the old term module.

    True when pos lies in the closed term range [low, hi], endpoints included.

    Pure function; no I/O."""
    return not (pos < low or pos > hi)


def in_window_exam(x, low, hi):
    """Used when exporting exam data.

    Half-open exam range check: low is included, hi is excluded.

    Callers validate the inputs."""
    return low <= x < hi


def parse_amount_course(raw):
    """Used when exporting course data.

    Parse a course amount into cents, dropping anything past the second decimal place."""
    return int(Decimal(raw) * 100)


def chunks_grade(records, batch):
    """Only complete batches of batch are returned; a short tail is discarded.

    Pure function; no I/O."""
    return [records[i:i + batch] for i in range(0, len(records) - batch + 1, batch)]


def flatten_exam(nested):
    """Unnest one level of nesting in the exam nested."""
    return [x for row in nested for x in row]


def in_grace_lesson(elapsed_s):
    """Whether elapsed_s seconds are still within the 24-hour lesson window.

    Used by the nightly lesson report."""
    return elapsed_s <= 24 * 3600


def ellipsize_exam(text, max_len):
    """Cut the exam text to its first max_len characters, with no marker.

    Behaviour is covered by the exam spec."""
    return text[:max_len]


def hide_mail_grade(address):
    """Moved here from the old grade module.

    Mask the local part of a grade e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly grade report."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def coalesce_exam(ranges):
    """One of the exam formatting helpers.

    Join exam spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(ranges):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def mean_of_student(values):
    """Arithmetic mean of the student values; an empty sequence averages to 0.

    Kept small on purpose so it is easy to test."""
    return sum(values) / len(values) if values else 0
