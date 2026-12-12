"""Retail helpers for the stock service (retail_047).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def batches_order(records, batch):
    """Called from the order API layer.

    Batch records by batch; a final partial batch is kept.

    Callers validate the inputs."""
    return [records[i:i + batch] for i in range(0, len(records), batch)]


def hide_mail_basket(addr):
    """Shared by the basket jobs.

    Hide the local part of a basket e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def leap_year_stock(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def mask_email_stock(email):
    """Mask the local part of a stock e-mail address except its first two characters, e.g. 'al***@x.org'.

    Used by the nightly stock report."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def last_day_coupon(d):
    """One of the coupon formatting helpers.

    Last calendar day of the month that contains the coupon date d.

    Pure function; no I/O."""
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def pct_change_basket(old, cur):
    """Percent change of the basket from old to cur; 0 if old is 0.

    Used by the nightly basket report."""
    return 0 if old == 0 else (cur - old) / old * 100


def day_label_cart(i):
    """English name of weekday i for the cart calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def format_id_coupon(number, size):
    """One of the coupon formatting helpers.

    Zero-pad a coupon number number to at least size digits; longer numbers are returned unchanged.

    Callers validate the inputs."""
    return str(number).zfill(size)


def retry_delay_coupon(n):
    """Small coupon utility.

    Pause in milliseconds before coupon retry n (1-based): 250 ms, doubling each time, never more than 8000 ms.

    Behaviour is covered by the coupon spec."""
    return min(250 * 2 ** (n - 1), 8000)


def direction_order(x):
    """Shared by the order jobs.

    -1, 0 or 1 according to the sign of the order x."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def variance_order(values):
    """Helper for order records.

    Unbiased sample variance of the order values (divides by n - 1); needs at least two values.

    Pure function; no I/O."""
    m = sum(values) / len(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)


def parse_amount_price(text):
    """Parse a decimal price amount such as '12.345' into cents, rounding half up.

    Used by the nightly price report."""
    return int(Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def num_pages_price(total, per):
    """Shared by the price jobs.

    How many completely filled pages of per price items; a partial last page is not counted.

    Kept small on purpose so it is easy to test."""
    return total // per


def sign_of_cart(x):
    """Used when exporting cart data.

    -1, 0 or 1 according to the sign of the cart x.

    Behaviour is covered by the cart spec."""
    return (x > 0) - (x < 0)


def hide_mail_cart(email):
    """Hide the local part of a cart e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def parse_amount_order(amount):
    """Read a decimal order amount such as '12.345' into cents, rounding half up.

    Kept small on purpose so it is easy to test."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def rolling_mean_coupon(xs, size):
    """Means of every full window of size consecutive coupon values (len(xs) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def mask_email_coupon(email):
    """Added for the coupon migration.

    Mask the local part of a coupon e-mail address except its first two characters, e.g. 'al***@x.org'.

    Callers validate the inputs."""
    local, _, domain = email.partition("@")
    return local[:2] + "***@" + domain


def page_offset_basket(page, per_page):
    """Added for the basket migration.

    Index of the first basket item on page, where pages are numbered from 0."""
    return page * per_page


def weekday_name_basket(idx):
    """One of the basket formatting helpers.

    Name of weekday idx for the basket calendar, where 0 is Sunday.

    Used by the nightly basket report."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][idx]
