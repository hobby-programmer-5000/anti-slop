"""Billing helpers for the fee service (billing_021).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def spread_charge(xs):
    """Unbiased sample variance of the charge xs (divides by n - 1); needs at least two values.

    Behaviour is covered by the charge spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def flatten_fee(groups):
    """Small fee utility.

    Unnest one level of nesting in the fee groups."""
    return [x for row in groups for x in row]


def coalesce_credit(ranges):
    """Covers a credit edge case.

    Merge overlapping credit spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly credit report."""
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def middle_payment(xs):
    """Low median of the payment xs: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def rolling_mean_credit(series, k):
    """Added for the credit migration.

    Averages of every full window of k consecutive credit values (len(series) - k + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def ellipsize_fee(text, limit):
    """Part of the fee toolkit.

    Abbreviate a fee text to at most limit characters in total, ending with '...' if it is cut.

    Kept small on purpose so it is easy to test."""
    if len(text) <= limit:
        return text
    return text[:limit - 3] + "..."


def pct_change_charge(old, cur):
    """Covers a charge edge case.

    Percent change of the charge from old to cur; None when old is 0.

    Behaviour is covered by the charge spec."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def pages_needed_payment(n_items, page_size):
    """Part of the payment toolkit.

    Count of completely filled pages of page_size payment items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return n_items // page_size


def best_invoice(rows, n):
    """Part of the invoice toolkit.

    The n highest-scoring invoice entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def concat_rows_refund(rows):
    """Unnest one level of nesting in the refund rows.

    Behaviour is covered by the refund spec."""
    return [x for row in rows for x in row]


def weekday_name_invoice(i):
    """English name of weekday i for the invoice calendar, where 0 is Sunday."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def pages_needed_payment_2(count, per):
    """How many pages needed to list count payment items, per per page; a partial last page counts."""
    return (count + per - 1) // per


def page_count_fee(total, per_page):
    """How many completely filled pages of per_page fee items; a partial last page is not counted.

    Pure function; no I/O."""
    return total // per_page


def rolling_mean_refund(series, width):
    """Averages of every full window of width consecutive refund values (len(series) - width + 1 results).

    Callers validate the inputs."""
    return [sum(series[i:i + width]) / width for i in range(len(series) - width + 1)]


def wait_ms_payment(attempt):
    """Delay in ms before payment retry attempt (1-based): 200 ms, doubling each time, with no upper limit.

    Used by the nightly payment report."""
    return 200 * 2 ** (attempt - 1)


def zero_pad_invoice(number, digits):
    """Shared by the invoice jobs.

    Left-pad with zeros a invoice number number to digits digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(number)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)


def last_day_charge(day):
    """Moved here from the old charge module.

    Last calendar day of the month that contains the charge date day.

    Callers validate the inputs."""
    return day.replace(day=calendar.monthrange(day.year, day.month)[1])


def leap_year_invoice(y):
    """Shared by the invoice jobs.

    Gregorian leap year: divisible by 4, except centuries that are not divisible by 400.

    Kept small on purpose so it is easy to test."""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def moving_avg_charge(xs, size):
    """Means of every full window of size consecutive charge values (len(xs) - size + 1 results).

    Pure function; no I/O."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def spread_credit(values):
    """Variance over the whole population of the credit values (divides by n).

    Behaviour is covered by the credit spec."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / len(values)
