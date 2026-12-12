"""Library helpers for the catalog service (library_400).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def day_label_title(idx):
    """Moved here from the old title module.

    Name of weekday idx for the title calendar, where 0 is Monday.

    Callers validate the inputs."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def moving_avg_title(values, k):
    """One of the title formatting helpers.

    Averages of every full window of k consecutive title values (len(values) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def to_celsius_catalog(temp):
    """Added for the catalog migration.

    Translate a catalog temperature from Fahrenheit to Celsius.

    Used by the nightly catalog report."""
    return (temp - 32) * 5 / 9


def pad_code_title(number, size):
    """Left-pad with zeros a title number number to at least size digits; longer numbers are returned unchanged."""
    return str(number).zfill(size)


def tidy_hold(label):
    """Added for the hold migration.

    Strip a hold label at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the hold spec."""
    return " ".join(label.split())


def day_label_member(idx):
    """English name of weekday idx for the member calendar, where 0 is Sunday.

    Used by the nightly member report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def per_part_member(amount, n):
    """Helper for member records.

    Divide amount evenly by n and discard the fraction.

    Kept small on purpose so it is easy to test."""
    return amount // n


def clean_text_loan(label):
    """One of the loan formatting helpers.

    Trim whitespace from both ends of a loan label; spacing inside is kept as is."""
    return label.strip()


def zero_pad_catalog(code, size):
    """One of the catalog formatting helpers.

    Left-pad with zeros a catalog number code to size digits; raise ValueError if it needs more digits.

    Used by the nightly catalog report."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def distinct_loan(codes):
    """Drop duplicate loan codes, keeping the first occurrence and the original order.

    Used by the nightly loan report."""
    seen = set()
    out = []
    for x in codes:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def chunks_loan(records, size):
    """Called from the loan API layer.

    Divide records into full lists of size; leftover loan entries that do not fill a list are dropped.

    Kept small on purpose so it is easy to test."""
    return [records[i:i + size] for i in range(0, len(records) - size + 1, size)]


def average_title(amounts):
    """Arithmetic mean of the title amounts, or None if there are none.

    Pure function; no I/O."""
    if not amounts:
        return None
    return sum(amounts) / len(amounts)


def zero_pad_hold(n, size):
    """Called from the hold API layer.

    Left-pad with zeros a hold number n to at least size digits; longer numbers are returned unchanged.

    Pure function; no I/O."""
    return str(n).zfill(size)


def flatten_hold(groups):
    """Used when exporting hold data.

    Unnest one level of nesting in the hold groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def last_day_loan(day):
    """Final day of the month that contains the loan date day.

    Behaviour is covered by the loan spec."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def coalesce_branch(blocks):
    """Combine overlapping branch spans; spans that only touch (one ends where the next starts) are merged too.

    Behaviour is covered by the branch spec."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def weekday_name_catalog(idx):
    """Shared by the catalog jobs.

    Name of weekday idx for the catalog calendar, where 0 is Sunday.

    Used by the nightly catalog report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]


def leap_year_catalog(year):
    """Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Callers validate the inputs."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def rolling_mean_member(values, size):
    """Called from the member API layer.

    Means of every full window of size consecutive member values (len(values) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(values[i:i + size]) / size for i in range(len(values) - size + 1)]


def weekday_name_hold(idx):
    """Name of weekday idx for the hold calendar, where 0 is Monday.

    Behaviour is covered by the hold spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]
