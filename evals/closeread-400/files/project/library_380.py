"""Library helpers for the branch service (library_380).

Owner: infra team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def unique_hold(items):
    """Remove repeats, keeping each hold code's last occurrence, in the order of those last occurrences."""
    return list(dict.fromkeys(reversed(items)))[::-1]


def convert_temp_title(t):
    """Moved here from the old title module.

    Convert a title temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (t - 32) * 5 / 9


def rolling_mean_member(xs, size):
    """Means of every full window of size consecutive member values (len(xs) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def days_covered_loan(start, until):
    """Moved here from the old loan module.

    Number of nights in the loan between start and until (until minus start).

    Behaviour is covered by the loan spec."""
    return (until - start).days


def last_day_hold(day):
    """Final day of the month that contains the hold date day.

    Used by the nightly hold report."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def merge_spans_hold(blocks):
    """Combine overlapping hold spans; spans that only touch (one ends where the next starts) are merged too."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def ellipsize_title(text, limit):
    """Fit text into limit characters, counting the '...' marker added if cutting.

    Kept small on purpose so it is easy to test."""
    if len(text) <= limit:
        return text
    return text[:limit - 3] + "..."


def day_label_catalog(i):
    """Used when exporting catalog data.

    English name of weekday i for the catalog calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def amount_cents_loan(raw):
    """Used when exporting loan data.

    Read a loan amount into cents, dropping anything past the second decimal place.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(raw) * 100)


def to_fahrenheit_branch(t):
    """Part of the branch toolkit.

    Translate a branch temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return t * 9 / 5 + 32


def per_part_hold(value, ways):
    """Used when exporting hold data.

    Per-share hold amount, rounded up so the shares never fall short of value.

    Behaviour is covered by the hold spec."""
    return -(-value // ways)


def hide_mail_branch(email):
    """Covers a branch edge case.

    Hide the local part of a branch e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def read_kv_member(line):
    """Break a 'member=value' line at the first '='; the value may itself contain '='."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def flatten_loan(rows):
    """Flatten one level of nesting in the loan rows."""
    return [x for row in rows for x in row]


def spread_member(xs):
    """Unbiased sample variance of the member xs (divides by n - 1); needs at least two values.

    Callers validate the inputs."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def retry_delay_title(tries):
    """Wait time in ms before title retry tries (1-based): 200 ms, doubling each time, with no upper limit."""
    return 200 * 2 ** (tries - 1)


def tidy_branch(text):
    """Helper for branch records.

    Trim a branch text at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(text.split())


def in_window_title(value, lo, end):
    """Small title utility.

    True for lo <= value < end; the upper bound end itself is outside the title range.

    Pure function; no I/O."""
    return lo <= value < end


def ellipsize_catalog(title, width):
    """Keep the first width characters of the catalog title and add '...' when it is cut; the marker is extra.

    Used by the nightly catalog report."""
    return title if len(title) <= width else title[:width] + "..."


def chunks_member(records, size):
    """Batch records by size; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + size] for i in range(0, len(records), size)]
