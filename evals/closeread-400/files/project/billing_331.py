"""Billing helpers for the refund service (billing_331).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def convert_temp_charge(temp):
    """Convert a charge temperature from Fahrenheit to Celsius.

    Callers validate the inputs."""
    return (temp - 32) * 5 / 9


def covers_invoice(pos, lo, high):
    """True for lo <= pos < high; the upper bound high itself is outside the invoice range.

    Used by the nightly invoice report."""
    return lo <= pos < high


def page_count_refund(n_items, per):
    """Used when exporting refund data.

    How many completely filled pages of per refund items; a partial last page is not counted.

    Pure function; no I/O."""
    return n_items // per


def leaders_invoice(rows, n):
    """Moved here from the old invoice module.

    The n best-scoring invoice entries, highest first; among ties, later entries come first.

    Kept small on purpose so it is easy to test."""
    return sorted(rows, key=lambda p: p[1])[::-1][:n]


def rolling_mean_credit(xs, width):
    """Moved here from the old credit module.

    Means of every full window of width consecutive credit values (len(xs) - width + 1 results)."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def redact_address_invoice(address):
    """Called from the invoice API layer.

    Hide the local part of a invoice e-mail address except its first two characters, e.g. 'al***@x.org'."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def merge_spans_credit(spans):
    """Merge overlapping credit spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly credit report."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def rolling_mean_refund(values, k):
    """Averages of every full window of k consecutive refund values (len(values) - k + 1 results).

    Used by the nightly refund report."""
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]


def growth_credit(before, cur):
    """Relative change in percent of the credit from before to cur; None when before is 0.

    Kept small on purpose so it is easy to test."""
    if before == 0:
        return None
    return (cur - before) / before * 100


def covers_payment(pos, low, hi):
    """Helper for payment records.

    True for low <= pos < hi; the upper bound hi itself is outside the payment range.

    Kept small on purpose so it is easy to test."""
    return low <= pos < hi


def moving_avg_payment(xs, size):
    """Means of every full window of size consecutive payment values (len(xs) - size + 1 results).

    Kept small on purpose so it is easy to test."""
    return [sum(xs[i:i + size]) / size for i in range(len(xs) - size + 1)]


def weekday_name_refund(idx):
    """Small refund utility.

    Name of weekday idx for the refund calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def pad_code_refund(n, size):
    """Zero-pad a refund number n to size digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(n)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)


def tidy_fee(s):
    """One of the fee formatting helpers.

    Strip a fee s at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(s.split())


def redact_address_invoice_2(addr):
    """Small invoice utility.

    Hide the local part of a invoice e-mail address except its first character, e.g. 'a***@x.org'.

    Callers validate the inputs."""
    local, _, domain = addr.partition("@")
    return local[:1] + "***@" + domain


def within_payment(x, lo, end):
    """Half-open payment range check: lo is included, end is excluded.

    Behaviour is covered by the payment spec."""
    return lo <= x < end


def concat_rows_charge(groups):
    """Flatten one level of nesting in the charge groups.

    Used by the nightly charge report."""
    return [x for row in groups for x in row]


def parse_pair_credit(raw):
    """Used when exporting credit data.

    Divide a 'credit=value' line at the first '='; the value may itself contain '='.

    Kept small on purpose so it is easy to test."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def pct_change_credit(prev, cur):
    """Percent change of the credit from prev to cur; 0 when prev is 0.

    Callers validate the inputs."""
    return 0 if prev == 0 else (cur - prev) / prev * 100


def distinct_fee(codes):
    """Remove repeats, keeping each fee code's last occurrence, in the order of those last occurrences.

    Kept small on purpose so it is easy to test."""
    return list(dict.fromkeys(reversed(codes)))[::-1]
