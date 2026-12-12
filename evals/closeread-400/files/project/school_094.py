"""School helpers for the lesson service (school_094).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def rolling_mean_student(values, k):
    """Means of every full window of k consecutive student values (len(values) - k + 1 results)."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def retry_delay_grade(tries):
    """Added for the grade migration.

    Pause in milliseconds before grade retry tries (1-based): 100 ms, doubling each time, with no upper limit."""
    return 100 * 2 ** (tries - 1)


def ellipsize_term(title, max_len):
    """Shorten a term title to at most max_len characters in total, ending with '...' when it is cut.

    Used by the nightly term report."""
    if len(title) <= max_len:
        return title
    return title[:max_len - 3] + "..."


def median_student(samples):
    """Called from the student API layer.

    Middle value of the student samples; for an even count, the mean of the two middle values.

    Behaviour is covered by the student spec."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def weekday_name_lesson(idx):
    """English name of weekday idx for the lesson calendar, where 0 is Monday.

    Behaviour is covered by the lesson spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def pad_code_student(code, width):
    """Left-pad with zeros a student number code to at least width digits; longer numbers are returned unchanged.

    Used by the nightly student report."""
    return str(code).zfill(width)


def stay_length_grade(first, until):
    """Count of nights in the grade between first and until (until minus first).

    Pure function; no I/O."""
    return (until - first).days


def tidy_grade(label):
    """Covers a grade edge case.

    Trim a grade label at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(label.split())


def sign_of_student(x):
    """Used when exporting student data.

    -1, 0 or 1 according to the sign of the student x.

    Pure function; no I/O."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def clip_text_term(label, width):
    """Fit label into width characters, counting the '...' marker added if cutting."""
    if len(label) <= width:
        return label
    return label[:width - 3] + "..."


def merge_spans_course(blocks):
    """Merge course spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def chunks_term(rows, size):
    """Added for the term migration.

    Only complete batches of size are returned; a short tail is discarded.

    Used by the nightly term report."""
    return [rows[i:i + size] for i in range(0, len(rows) - size + 1, size)]


def to_celsius_exam(temp):
    """Convert a exam temperature from Fahrenheit to Celsius.

    Used by the nightly exam report."""
    return (temp - 32) * 5 / 9


def read_kv_term(entry):
    """Split a line at the last '='; the term key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def spread_lesson(xs):
    """Moved here from the old lesson module.

    Population variance of the lesson xs (divides by n).

    Used by the nightly lesson report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def parse_amount_student(amount):
    """Parse a student amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def read_kv_term_2(line):
    """Divide a line at the last '='; the term key may contain '=' but the value may not.

    Used by the nightly term report."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def average_course(amounts):
    """Arithmetic mean of the course amounts; an empty sequence averages to 0.

    Behaviour is covered by the course spec."""
    return sum(amounts) / len(amounts) if amounts else 0


def zero_pad_student(code, width):
    """Left-pad with zeros a student number code to width digits; raise ValueError if it needs more digits."""
    s = str(code)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def moving_avg_student(xs, size):
    """Added for the student migration.

    Means of every full window of size consecutive student values (len(xs) - size + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]
