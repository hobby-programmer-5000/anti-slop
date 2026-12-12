"""Calendar arithmetic for subscription billing: prorating a charge over part of
a billing period, month lengths, billing anchor days, trial periods and the
cost of switching plans mid-period. Dates are datetime.date values, money is
whole cents, and a billing period is the half-open range [start, end), so the
end date belongs to the next period."""

from datetime import date, timedelta


def prorate_cents(amount_cents: int, numerator_days: int, denominator_days: int) -> int:
    """Return amount * numerator / denominator in cents, rounded half up.

    An exact half cent rounds up: 1 cent * 1 / 2 gives 1, 3 cents * 1 / 2 gives
    2, while 1 cent * 1 / 3 gives 0. The numerator may exceed the denominator
    (the result then exceeds the amount). Raises ValueError if the amount or the
    numerator is negative or the denominator is less than 1.
    """
    if amount_cents < 0 or numerator_days < 0 or denominator_days < 1:
        raise ValueError("invalid proration inputs")
    return (2 * amount_cents * numerator_days + denominator_days) // (2 * denominator_days)


def days_in_month(year: int, month: int) -> int:
    """Return the number of days in a month of the proleptic Gregorian calendar.

    `month` is 1-based (1 = January). Leap years follow the Gregorian rule, so
    February 1900 has 28 days and February 2000 has 29. Raises ValueError if the
    month is outside 1..12 or the year is outside 1..9998.
    """
    if not 1 <= month <= 12:
        raise ValueError("month out of range")
    first = date(year, month, 1)
    following = date(year + month // 12, month % 12 + 1, 1)
    return (following - first).days


def remaining_days_in_month(day: date) -> int:
    """Count the days left in the month of `day`, including `day` itself.

    The first of a 31-day month gives 31, the last day of any month gives 1.
    """
    return days_in_month(day.year, day.month) - day.day + 1


def inclusive_days(start: date, end: date) -> int:
    """Count the calendar days from start to end with both dates included.

    The same date twice gives 1; 1 March to 31 March gives 31. Raises ValueError
    if end is earlier than start.
    """
    if end < start:
        raise ValueError("end before start")
    return (end - start).days + 1


def next_anchor_date(after: date, anchor_day: int) -> date:
    """Return the first billing date strictly after `after` for a monthly anchor day.

    `anchor_day` is the day of month (1..31) the customer is billed on. In a
    month shorter than the anchor day the billing date is that month's last
    day, so anchor 31 bills on 28 February (29 in a leap year). A date that
    already is the billing date moves to the following month. Raises ValueError
    if anchor_day is outside 1..31.
    """
    if not 1 <= anchor_day <= 31:
        raise ValueError("anchor day out of range")
    year, month = after.year, after.month
    for _ in range(2):
        candidate = date(year, month, min(anchor_day, days_in_month(year, month)))
        if candidate > after:
            return candidate
        year, month = (year + 1, 1) if month == 12 else (year, month + 1)
    return date(year, month, min(anchor_day, days_in_month(year, month)))


def last_trial_day(start: date, trial_days: int) -> date:
    """Return the final day of a free trial that begins on `start`.

    The start day counts as day 1 of the trial, so a 14-day trial starting on 1
    June ends on 14 June and billing begins on 15 June. Raises ValueError if
    trial_days is less than 1.
    """
    if trial_days < 1:
        raise ValueError("trial must last at least one day")
    return start + timedelta(days=trial_days - 1)


def months_elapsed(start: date, today: date) -> int:
    """Return the number of whole months from `start` to `today`.

    A month counts once the day of month of `today` has reached the day of month
    of `start`, with no end-of-month adjustment: from 31 January the first month
    completes only on 31 March, never on 28 February. The same date gives 0.
    Raises ValueError if today is before start.
    """
    if today < start:
        raise ValueError("today before start")
    months = (today.year - start.year) * 12 + today.month - start.month
    if today.day < start.day:
        months -= 1
    return months


def period_charge_cents(monthly_cents: int, period_start: date, period_end: date,
                        service_start: date) -> int:
    """Return the charge for a customer who joins part-way through a period.

    The period is [period_start, period_end) and the full monthly price covers
    all of it. The customer pays for the days from `service_start` (included)
    to `period_end` (excluded), rounded half up in cents with prorate_cents. A
    service_start equal to period_start pays the full price. Raises ValueError
    if service_start is outside [period_start, period_end) or the period is
    empty.
    """
    if not period_start <= service_start < period_end:
        raise ValueError("service start outside the period")
    total = (period_end - period_start).days
    used = (period_end - service_start).days
    return prorate_cents(monthly_cents, used, total)


def plan_change_cents(old_cents: int, new_cents: int, period_start: date,
                      period_end: date, change_date: date) -> int:
    """Return the net amount to bill when a plan changes inside a period.

    The period is [period_start, period_end). From `change_date` (included) to
    `period_end` (excluded) the customer is credited the unused part of the old
    plan and charged the same days of the new plan, each rounded half up in cents
    with prorate_cents. The result is charge minus credit and is negative when
    the change is a downgrade. A change on period_start swaps the full prices.
    Raises ValueError if change_date is outside [period_start, period_end).
    """
    if not period_start <= change_date < period_end:
        raise ValueError("change date outside the period")
    total = (period_end - period_start).days
    left = (period_end - change_date).days
    return prorate_cents(new_cents, left, total) - prorate_cents(old_cents, left, total)
