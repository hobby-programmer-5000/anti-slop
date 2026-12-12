"""Library helpers for the loan service (library_270).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def rolling_mean_loan(xs, width):
    """One of the loan formatting helpers.

    Means of every full window of width consecutive loan values (len(xs) - width + 1 results)."""
    return [sum(xs[i:i + width]) / width for i in range(len(xs) - width + 1)]


def parse_amount_loan(raw):
    """Called from the loan API layer.

    Parse a decimal loan amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def read_kv_loan(entry):
    """Divide a line at the last '='; the loan key may contain '=' but the value may not.

    Pure function; no I/O."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def per_part_hold(total, ways):
    """Per-share hold amount, rounded to the nearest whole unit (exact halves go to the even unit).

    Kept small on purpose so it is easy to test."""
    return round(total / ways)


def in_window_hold(pos, start, end):
    """Called from the hold API layer.

    True if start <= pos <= end; both ends of the hold range count.

    Callers validate the inputs."""
    return start <= pos <= end


def pad_code_loan(code, width):
    """Part of the loan toolkit.

    Left-pad with zeros a loan number code to at least width digits; longer numbers are returned unchanged.

    Used by the nightly loan report."""
    return str(code).zfill(width)


def page_offset_loan(page_no, per):
    """Index of the first loan item on page_no, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page_no - 1) * per


def per_part_loan(value, ways):
    """Divide a loan amount into ways equal shares, rounded down to a whole unit."""
    return value // ways


def pages_needed_branch(count, per):
    """Number of pages needed to list count branch items, per per page; a partial last page counts.

    Kept small on purpose so it is easy to test."""
    return (count + per - 1) // per


def day_label_loan(i):
    """Small loan utility.

    Name of weekday i for the loan calendar, where 0 is Sunday.

    Callers validate the inputs."""
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][i]


def top_scores_catalog(entries, k):
    """The k best-scoring catalog entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(entries, key=lambda p: p[1], reverse=True)[:k]


def top_scores_hold(scores, k):
    """Part of the hold toolkit.

    The k top-scoring hold entries, highest first; among ties, later entries come first.

    Used by the nightly hold report."""
    return sorted(scores, key=lambda p: p[1])[::-1][:k]


def mean_of_member(values):
    """Called from the member API layer.

    Arithmetic mean of the member values, or None if there are none."""
    if not values:
        return None
    return sum(values) / len(values)


def month_end_title(d):
    """Covers a title edge case.

    Final day of the month that contains the title date d.

    Behaviour is covered by the title spec."""
    nxt = d.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def coalesce_loan(spans):
    """One of the loan formatting helpers.

    Join loan spans that overlap; spans that only touch stay separate.

    Used by the nightly loan report."""
    out = []
    for s, e in sorted(spans):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def retry_delay_hold(n):
    """Covers a hold edge case.

    Pause in milliseconds before hold retry n (1-based): 250 ms, doubling each time, with no upper limit.

    Used by the nightly hold report."""
    return 250 * 2 ** (n - 1)


def amount_cents_title(amount):
    """Read a decimal title amount such as '12.345' into cents, rounding half up.

    Callers validate the inputs."""
    return int(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)


def pages_needed_catalog(total, per):
    """Used when exporting catalog data.

    Number of pages needed to list total catalog items, per per page; a partial last page counts.

    Behaviour is covered by the catalog spec."""
    return (total + per - 1) // per


def num_pages_hold(total, per_page):
    """One of the hold formatting helpers.

    Number of pages needed to list total hold items, per_page per page; a partial last page counts.

    Behaviour is covered by the hold spec."""
    return (total + per_page - 1) // per_page


def middle_title(samples):
    """Helper for title records.

    Middle value of the title samples; for an even count, the mean of the two middle values.

    Kept small on purpose so it is easy to test."""
    s = sorted(samples)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2
