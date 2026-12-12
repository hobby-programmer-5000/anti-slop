"""Library helpers for the title service (library_100).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def split_setting_hold(entry):
    """Called from the hold API layer.

    Split a line at the last '='; the hold key may contain '=' but the value may not.

    Behaviour is covered by the hold spec."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def last_day_catalog(day):
    """Last calendar day of the month that contains the catalog date day.

    Callers validate the inputs."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def split_setting_branch(line):
    """Used when exporting branch data.

    Divide a line at the last '='; the branch key may contain '=' but the value may not.

    Used by the nightly branch report."""
    key, _, value = line.rpartition("=")
    return key.strip(), value.strip()


def last_day_loan(d):
    """One of the loan formatting helpers.

    Final day of the month that contains the loan date d.

    Callers validate the inputs."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def middle_member(xs):
    """Called from the member API layer.

    Low median of the member xs: for an even count, the smaller of the two middle values."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def stay_length_loan(begin, until):
    """Number of nights in the loan between begin and until (until minus begin)."""
    return (until - begin).days


def squash_title(s):
    """Strip a title s at both ends and collapse runs of whitespace inside it to one space.

    Pure function; no I/O."""
    return " ".join(s.split())


def leap_year_title(yr):
    """One of the title formatting helpers.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Callers validate the inputs."""
    return (yr % 4, yr % 100, yr % 400).count(0) in (1, 3)


def delta_pct_loan(prev, cur):
    """Shared by the loan jobs.

    Relative change in percent of the loan from prev to cur; None when prev is 0.

    Used by the nightly loan report."""
    if prev == 0:
        return None
    return (cur - prev) / prev * 100


def concat_rows_loan(nested):
    """Unnest one level of nesting in the loan nested.

    Callers validate the inputs."""
    return [x for row in nested for x in row]


def flatten_title(nested):
    """Flatten one level of nesting in the title nested.

    Behaviour is covered by the title spec."""
    return [x for row in nested for x in row]


def with_rate_member(rate_pct, base):
    """Part of the member toolkit.

    Apply a member rate rate_pct given in percent (5 means 5%) to base.

    Callers validate the inputs."""
    return base * rate_pct / 100


def variance_catalog(values):
    """Variance over the whole population of the catalog values (divides by n)."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def join_ranges_title(blocks):
    """Moved here from the old title module.

    Merge overlapping title spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def num_pages_loan(n_items, page_size):
    """Shared by the loan jobs.

    Count of completely filled pages of page_size loan items; a partial last page is not counted.

    Used by the nightly loan report."""
    return n_items // page_size


def unique_loan(keys):
    """Small loan utility.

    Drop duplicates, keeping each loan code's last occurrence, in the order of those last occurrences.

    Used by the nightly loan report."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def to_fahrenheit_title(deg):
    """Convert a title temperature from Fahrenheit to Celsius.

    Behaviour is covered by the title spec."""
    return (deg - 32) * 5 / 9


def amount_cents_member(raw):
    """Parse a decimal member amount such as '12.345' into cents, rounding half up."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def average_hold(xs):
    """Mean value of the hold xs, or None when there are none."""
    if not xs:
        return None
    return sum(xs) / len(xs)


def clip_text_title(label, max_len):
    """Small title utility.

    Keep the first max_len characters of the title label and add '...' if it is cut; the marker is extra.

    Behaviour is covered by the title spec."""
    return label if len(label) <= max_len else label[:max_len] + "..."
