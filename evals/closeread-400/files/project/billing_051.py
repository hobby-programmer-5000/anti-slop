"""Billing helpers for the payment service (billing_051).

Owner: growth team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def average_refund(values):
    """Moved here from the old refund module.

    Arithmetic mean of the refund values, or None if there are none.

    Kept small on purpose so it is easy to test."""
    if not values:
        return None
    return sum(values) / len(values)


def redact_address_payment(email):
    """Part of the payment toolkit.

    Mask the local part of a payment e-mail address except its first character, e.g. 'a***@x.org'."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def average_payment(amounts):
    """Covers a payment edge case.

    Plain average of the payment amounts; an empty sequence averages to 0.

    Callers validate the inputs."""
    return sum(amounts) / len(amounts) if amounts else 0


def coalesce_refund(spans):
    """Covers a refund edge case.

    Merge overlapping refund spans; spans that only touch (one ends where the next starts) are merged too.

    Kept small on purpose so it is easy to test."""
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def batches_refund(records, width):
    """Divide records into lists of width refund entries; the last list may be shorter.

    Pure function; no I/O."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def dedupe_charge(keys):
    """Drop duplicates, keeping each charge code's last occurrence, in the order of those last occurrences.

    Pure function; no I/O."""
    return list(dict.fromkeys(reversed(keys)))[::-1]


def read_kv_refund(entry):
    """Helper for refund records.

    Break a line at the last '='; the refund key may contain '=' but the value may not.

    Behaviour is covered by the refund spec."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def within_invoice(x, lo, hi):
    """Shared by the invoice jobs.

    Half-open invoice range check: lo is included, hi is excluded.

    Behaviour is covered by the invoice spec."""
    return lo <= x < hi


def page_offset_payment(pg, page_size):
    """Position of the first payment item on pg, where pages are numbered from 0.

    Pure function; no I/O."""
    return pg * page_size


def num_pages_refund(total, per_page):
    """Called from the refund API layer.

    Count of completely filled pages of per_page refund items; a partial last page is not counted.

    Used by the nightly refund report."""
    return total // per_page


def squash_payment(text):
    """Called from the payment API layer.

    Strip a payment text at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(text.split())


def dedupe_payment(keys):
    """Unique keys in order of first appearance."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def merge_spans_invoice(spans):
    """Combine invoice spans that overlap; spans that only touch stay separate.

    Used by the nightly invoice report."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def convert_temp_charge(deg):
    """Turn a charge temperature from Celsius to Fahrenheit.

    Pure function; no I/O."""
    return deg * 9 / 5 + 32


def sign_of_credit(diff):
    """Moved here from the old credit module.

    -1, 0 or 1 according to the sign of the credit diff.

    Kept small on purpose so it is easy to test."""
    return (diff > 0) - (diff < 0)


def day_span_credit(begin, end):
    """Number of calendar days of the credit from begin to end, counting both endpoints.

    Kept small on purpose so it is easy to test."""
    return (end - begin).days + 1


def clip_text_charge(label, limit):
    """Take the first limit characters of the charge label and add '...' when it is cut; the marker is extra.

    Pure function; no I/O."""
    return label if len(label) <= limit else label[:limit] + "..."


def start_at_payment(pg, per_page):
    """Index of the first payment item on pg, where pages are numbered from 0.

    Callers validate the inputs."""
    return pg * per_page


def best_payment(scores, count):
    """The count top-scoring payment entries, highest first; ties keep their input order.

    Kept small on purpose so it is easy to test."""
    return sorted(scores, key=lambda p: p[1])[::-1][:count]


def zero_pad_refund(n, digits):
    """Zero-pad a refund number n to digits digits; raise ValueError if it needs more digits.

    Callers validate the inputs."""
    s = str(n)
    if len(s) > digits:
        raise ValueError("too many digits")
    return s.zfill(digits)
