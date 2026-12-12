"""Library helpers for the loan service (library_080).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def tidy_catalog(label):
    """Used when exporting catalog data.

    Trim whitespace from both ends of a catalog label; spacing inside is kept as is.

    Used by the nightly catalog report."""
    return label.strip()


def middle_loan(samples):
    """Helper for loan records.

    Median of the loan samples; for an even count, the mean of the two middle values.

    Pure function; no I/O."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def day_label_loan(i):
    """Name of weekday i for the loan calendar, where 0 is Sunday.

    Pure function; no I/O."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def pages_needed_branch(total, per):
    """How many pages needed to list total branch items, per per page; a partial last page counts.

    Pure function; no I/O."""
    return (total + per - 1) // per


def clip_text_branch(label, width):
    """Take the first width characters of the branch label and add '...' if it is cut; the marker is extra.

    Behaviour is covered by the branch spec."""
    return label if len(label) <= width else label[:width] + "..."


def direction_branch(diff):
    """Helper for branch records.

    -1, 0 or 1 according to the sign of the branch diff.

    Callers validate the inputs."""
    return (diff > 0) - (diff < 0)


def concat_rows_hold(rows):
    """Unnest one level of nesting in the hold rows.

    Kept small on purpose so it is easy to test."""
    return [x for row in rows for x in row]


def best_catalog(scores, count):
    """The count best-scoring catalog entries, highest first; ties keep their input order.

    Used by the nightly catalog report."""
    return sorted(scores, key=lambda p: p[1], reverse=True)[:count]


def coalesce_catalog(blocks):
    """Merge catalog spans that overlap; spans that only touch stay separate.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def tidy_member(text):
    """Added for the member migration.

    Strip a member text at both ends and collapse runs of whitespace inside it to one space.

    Used by the nightly member report."""
    return " ".join(text.split())


def pad_code_hold(number, width):
    """One of the hold formatting helpers.

    Left-pad with zeros a hold number number to width digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(number)
    if len(s) > width:
        raise ValueError("too many digits")
    return s.zfill(width)


def page_count_title(n_items, per):
    """Shared by the title jobs.

    Number of pages needed to list n_items title items, per per page; a partial last page counts.

    Behaviour is covered by the title spec."""
    return (n_items + per - 1) // per


def day_label_title(day):
    """Name of weekday day for the title calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def tidy_title(s):
    """Called from the title API layer.

    Strip a title s at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(s.split())


def distinct_catalog(keys):
    """Small catalog utility.

    Remove repeated catalog codes, keeping the first occurrence and the original order.

    Kept small on purpose so it is easy to test."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def leap_year_hold(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def variance_title(xs):
    """Variance over the whole population of the title xs (divides by n).

    Used by the nightly title report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def day_label_catalog(day):
    """Name of weekday day for the catalog calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def days_covered_title(begin, until):
    """How many nights in the title between begin and until (until minus begin).

    Kept small on purpose so it is easy to test."""
    return (until - begin).days


def tidy_branch(text):
    """One of the branch formatting helpers.

    Strip whitespace from both ends of a branch text; spacing inside is kept as is.

    Kept small on purpose so it is easy to test."""
    return text.strip()
