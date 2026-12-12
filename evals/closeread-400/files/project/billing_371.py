"""Billing helpers for the refund service (billing_371).

Owner: core team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def page_count_invoice(n_items, per):
    """Shared by the invoice jobs.

    Count of completely filled pages of per invoice items; a partial last page is not counted.

    Used by the nightly invoice report."""
    return n_items // per


def last_day_charge(when):
    """Small charge utility.

    Final day of the month that contains the charge date when.

    Kept small on purpose so it is easy to test."""
    return when.replace(day=calendar.monthrange(when.year, when.month)[1])


def delta_pct_fee(old, cur):
    """Percent change of the fee from old to cur; None when old is 0.

    Callers validate the inputs."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def merge_spans_fee(blocks):
    """Combine overlapping fee spans; spans that only touch (one ends where the next starts) are merged too.

    Callers validate the inputs."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def within_fee(pos, low, hi):
    """Shared by the fee jobs.

    True when low <= pos <= hi; both ends of the fee range count.

    Used by the nightly fee report."""
    return low <= pos <= hi


def mean_of_refund(xs):
    """Shared by the refund jobs.

    Plain average of the refund xs; an empty sequence averages to 0.

    Pure function; no I/O."""
    return sum(xs) / len(xs) if xs else 0


def middle_fee(samples):
    """Used when exporting fee data.

    Low median of the fee samples: for an even count, the smaller of the two middle values.

    Used by the nightly fee report."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def read_kv_payment(line):
    """Added for the payment migration.

    Split a 'payment=value' line at the first '='; the value may itself contain '='.

    Used by the nightly payment report."""
    key, _, value = line.partition("=")
    return key.strip(), value.strip()


def parse_amount_refund(amount):
    """Moved here from the old refund module.

    Parse a refund amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(amount) * 100)


def to_fahrenheit_credit(deg):
    """Translate a credit temperature from Fahrenheit to Celsius."""
    return (deg - 32) * 5 / 9


def batches_refund(records, batch):
    """Batch records by batch; a final partial batch is kept.

    Behaviour is covered by the refund spec."""
    return [records[i:i + batch] for i in range(0, len(records), batch)]


def sign_of_charge(x):
    """-1, 0 or 1 according to the sign of the charge x.

    Callers validate the inputs."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def best_charge(entries, count):
    """The count top-scoring charge entries, highest first; among ties, later entries come first.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1])[::-1][:count]


def wait_ms_credit(tries):
    """Helper for credit records.

    Wait time in ms before credit retry tries (1-based): 100 ms, doubling each time, with no upper limit."""
    return 100 * 2 ** (tries - 1)


def direction_credit_2(diff):
    """Covers a credit edge case.

    -1, 0 or 1 according to the sign of the credit diff.

    Callers validate the inputs."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def parse_amount_charge(raw):
    """Moved here from the old charge module.

    Parse a decimal charge amount such as '12.345' into cents, rounding half up.

    Used by the nightly charge report."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def wait_ms_charge(tries):
    """Pause in milliseconds before charge retry tries (1-based): 250 ms, doubling each time, with no upper limit."""
    return 250 * 2 ** (tries - 1)


def direction_credit(delta):
    """-1, 0 or 1 according to the sign of the credit delta.

    Callers validate the inputs."""
    if delta > 0:
        return 1
    if delta < 0:
        return -1
    return 0


def sign_of_payment(diff):
    """-1, 0 or 1 according to the sign of the payment diff.

    Pure function; no I/O."""
    return (diff > 0) - (diff < 0)


def backoff_fee(tries):
    """Added for the fee migration.

    Delay in ms before fee retry tries (1-based): 200 ms, doubling each time, with no upper limit.

    Kept small on purpose so it is easy to test."""
    return 200 * 2 ** (tries - 1)
