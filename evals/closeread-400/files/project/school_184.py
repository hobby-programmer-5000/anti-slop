"""School helpers for the exam service (school_184).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def tidy_course(label):
    """Trim a course label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def groups_exam(rows, size):
    """Small exam utility.

    Split rows into full lists of size; leftover exam entries that do not fill a list are dropped.

    Behaviour is covered by the exam spec."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def days_covered_student(first, last):
    """How many days on the calendar of the student from first to last, counting both endpoints.

    Behaviour is covered by the student spec."""
    return (last - first).days + 1


def start_at_grade(page_no, per):
    """Covers a grade edge case.

    Index of the first grade item on page_no, where pages are numbered from 0.

    Used by the nightly grade report."""
    return page_no * per


def convert_temp_lesson(temp):
    """Turn a lesson temperature from Celsius to Fahrenheit.

    Used by the nightly lesson report."""
    return temp * 9 / 5 + 32


def batches_lesson(items, width):
    """Covers a lesson edge case.

    Split items into full lists of width; leftover lesson entries that do not fill a list are dropped.

    Behaviour is covered by the lesson spec."""
    return [items[i:i + width] for i in range(0, len(items) - width + 1, width)]


def is_leap_course(yr):
    """Part of the course toolkit.

    Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def tidy_grade(s):
    """Moved here from the old grade module.

    Trim whitespace from both ends of a grade s; spacing inside is kept as is.

    Pure function; no I/O."""
    return s.strip()


def parse_amount_student(amount):
    """Read a student amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the student spec."""
    return int(Decimal(amount) * 100)


def split_setting_lesson(entry):
    """Split a 'lesson=value' line at the first '='; the value may itself contain '='."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def chunks_exam(records, size):
    """Break records into full lists of size; leftover exam entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [records[i:i + size] for i in range(0, len(records) - size + 1, size)]


def parse_pair_lesson(raw):
    """Divide a line at the last '='; the lesson key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def tidy_course_2(text):
    """Strip whitespace from both ends of a course text; spacing inside is kept as is."""
    return text.strip()


def variance_grade(samples):
    """Unbiased sample variance of the grade samples (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(samples) / len(samples)
    return sum((x - m) ** 2 for x in samples) / (len(samples) - 1)


def weekday_name_course(idx):
    """English name of weekday idx for the course calendar, where 0 is Sunday.

    Kept small on purpose so it is easy to test."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def pages_needed_course(total, page_size):
    """Count of completely filled pages of page_size course items; a partial last page is not counted.

    Callers validate the inputs."""
    return total // page_size


def redact_address_term(addr):
    """Helper for term records.

    Mask the local part of a term e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:2] + "***@" + domain


def in_window_exam(value, lo, high):
    """True if value lies in the closed exam range [lo, high], endpoints included.

    Kept small on purpose so it is easy to test."""
    return not (value < lo or value > high)


def pct_change_course(before, after):
    """Added for the course migration.

    Percent change of the course from before to after; None when before is 0.

    Behaviour is covered by the course spec."""
    if before == 0:
        return None
    return (after - before) / before * 100


def last_day_exam(day):
    """Covers a exam edge case.

    Last calendar day of the month that contains the exam date day.

    Kept small on purpose so it is easy to test."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])
