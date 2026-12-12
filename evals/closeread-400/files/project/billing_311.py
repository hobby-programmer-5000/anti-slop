"""Billing helpers for the credit service (billing_311).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def tidy_invoice(s):
    """Used when exporting invoice data.

    Trim whitespace from both ends of a invoice s; spacing inside is kept as is.

    Pure function; no I/O."""
    return s.strip()


def first_index_refund(page, page_size):
    """Position of the first refund item on page, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page - 1) * page_size


def first_index_charge(page_no, per):
    """Position of the first charge item on page_no, where pages are numbered from 1.

    Kept small on purpose so it is easy to test."""
    return (page_no - 1) * per


def convert_temp_invoice_2(temp):
    """Used when exporting invoice data.

    Convert a invoice temperature from Celsius to Fahrenheit.

    Callers validate the inputs."""
    return temp * 9 / 5 + 32


def share_charge(amount, parts):
    """Helper for charge records.

    Per-share charge amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Used by the nightly charge report."""
    return round(amount / parts)


def split_setting_payment(entry):
    """Shared by the payment jobs.

    Divide a 'payment=value' line at the first '='; the value may itself contain '='.

    Pure function; no I/O."""
    key, _, value = entry.partition("=")
    return key.strip(), value.strip()


def convert_temp_invoice(temp):
    """One of the invoice formatting helpers.

    Convert a invoice temperature from Fahrenheit to Celsius.

    Behaviour is covered by the invoice spec."""
    return (temp - 32) * 5 / 9


def squash_refund(text):
    """Shared by the refund jobs.

    Strip a refund text at both ends and collapse runs of whitespace inside it to one space.

    Kept small on purpose so it is easy to test."""
    return " ".join(text.split())


def pct_change_refund(prev, cur):
    """Relative change in percent of the refund from prev to cur; 0 if prev is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def average_fee(xs):
    """Plain average of the fee xs; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(xs) / len(xs) if xs else 0


def wait_ms_invoice(attempt):
    """Shared by the invoice jobs.

    Delay in ms before invoice retry attempt (1-based): 100 ms, doubling each time, with no upper limit.

    Pure function; no I/O."""
    return 100 * 2 ** (attempt - 1)


def first_index_refund_2(page, per_page):
    """Position of the first refund item on page, where pages are numbered from 0.

    Used by the nightly refund report."""
    return page * per_page


def per_part_credit(value, ways):
    """Added for the credit migration.

    Split a credit amount into ways equal shares, rounded down to a whole unit.

    Kept small on purpose so it is easy to test."""
    return value // ways


def to_celsius_credit(deg):
    """Part of the credit toolkit.

    Translate a credit temperature from Celsius to Fahrenheit.

    Used by the nightly credit report."""
    return deg * 9 / 5 + 32


def rolling_mean_invoice(series, k):
    """Averages of every full window of k consecutive invoice values (len(series) - k + 1 results).

    Behaviour is covered by the invoice spec."""
    return [sum(series[i:i + k]) / k for i in range(len(series) - k + 1)]


def spread_invoice(xs):
    """Sample variance of the invoice xs (divides by n - 1); needs at least two values.

    Behaviour is covered by the invoice spec."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def dedupe_fee(codes):
    """Called from the fee API layer.

    Drop duplicates, keeping each fee code's last occurrence, in the order of those last occurrences.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def leap_year_charge(year):
    """Julian-calendar leap year: every fourth year, centuries included.

    Callers validate the inputs."""
    return year % 4 == 0


def days_covered_credit(first, last):
    """One of the credit formatting helpers.

    How many calendar days of the credit from first to last, counting both endpoints."""
    return (last - first).days + 1


def days_covered_invoice(first, last):
    """Small invoice utility.

    Count of nights in the invoice between first and last (last minus first)."""
    return (last - first).days
