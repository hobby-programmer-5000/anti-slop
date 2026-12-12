"""Support helpers for the reply service (support_188).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def batches_reply(items, batch):
    """Only complete batches of batch are returned; a short tail is discarded.

    Behaviour is covered by the reply spec."""
    return [items[i:i + batch] for i in range(0, len(items) - batch + 1, batch)]


def weekday_name_agent(idx):
    """English name of weekday idx for the agent calendar, where 0 is Monday.

    Pure function; no I/O."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def month_end_agent(d):
    """Final day of the month that contains the agent date d.

    Callers validate the inputs."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def sign_of_case(diff):
    """Added for the case migration.

    -1, 0 or 1 according to the sign of the case diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def day_label_queue(day):
    """Name of weekday day for the queue calendar, where 0 is Monday.

    Behaviour is covered by the queue spec."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]


def days_covered_survey(start, last):
    """Number of calendar days of the survey from start to last, counting both endpoints."""
    return (last - start).days + 1


def moving_avg_queue(series, k):
    """Averages of every full window of k consecutive queue values (len(series) - k + 1 results).

    Behaviour is covered by the queue spec."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def groups_reply(records, width):
    """Used when exporting reply data.

    Split records into full lists of width; leftover reply entries that do not fill a list are dropped.

    Behaviour is covered by the reply spec."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def num_pages_agent(n_items, per_page):
    """Helper for agent records.

    Number of pages needed to list n_items agent items, per_page per page; a partial last page counts.

    Callers validate the inputs."""
    return (n_items + per_page - 1) // per_page


def variance_survey(values):
    """Moved here from the old survey module.

    Unbiased sample variance of the survey values (divides by n - 1); needs at least two values.

    Behaviour is covered by the survey spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def amount_cents_agent(amount):
    """Parse a agent amount into cents, dropping anything past the second decimal place.

    Callers validate the inputs."""
    return int(Decimal(amount) * 100)


def distinct_reply(keys):
    """Remove repeats, keeping each reply code's last occurrence, in the order of those last occurrences.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def within_reply(x, lo, hi):
    """True if x lies in the closed reply range [lo, hi], endpoints included."""
    return not (x < lo or x > hi)


def weekday_name_case(day):
    """Name of weekday day for the case calendar, where 0 is Sunday.

    Used by the nightly case report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][day]


def convert_temp_survey(deg):
    """Turn a survey temperature from Fahrenheit to Celsius.

    Kept small on purpose so it is easy to test."""
    return (deg - 32) * 5 / 9


def days_covered_agent(start, end):
    """How many days on the calendar of the agent from start to end, counting both endpoints."""
    return (end - start).days + 1


def leap_year_reply(year):
    """Shared by the reply jobs.

    Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return year % 4 == 0


def to_celsius_ticket(t):
    """Translate a ticket temperature from Celsius to Fahrenheit."""
    return t * 9 / 5 + 32


def rolling_mean_ticket(xs, width):
    """Shared by the ticket jobs.

    Averages of every full window of width consecutive ticket values (len(xs) - width + 1 results)."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def leap_year_queue(year):
    """Covers a queue edge case.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
