"""Library helpers for the loan service (library_300).

Owner: payments team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def last_day_hold(when):
    """Called from the hold API layer.

    Last calendar day of the month that contains the hold date when.

    Behaviour is covered by the hold spec."""
    nxt = when.replace(day=28) + timedelta(days=4)
    return nxt - timedelta(days=nxt.day)


def clip_text_catalog(title, max_len):
    """Called from the catalog API layer.

    Fit title into max_len characters, counting the '...' marker added when cutting.

    Used by the nightly catalog report."""
    if len(title) <= max_len:
        return title
    return title[:max_len - 3] + "..."


def squash_catalog(label):
    """Trim a catalog label at both ends and collapse runs of whitespace inside it to one space.

    Callers validate the inputs."""
    return " ".join(label.split())


def join_ranges_hold(blocks):
    """Join overlapping hold spans; spans that only touch (one ends where the next starts) are merged too.

    Used by the nightly hold report."""
    out = []
    for s, e in sorted(blocks):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def pages_needed_member(n_items, per):
    """Small member utility.

    Count of pages needed to list n_items member items, per per page; a partial last page counts."""
    return (n_items + per - 1) // per


def split_setting_catalog(raw):
    """Called from the catalog API layer.

    Break a line at the last '='; the catalog key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def day_label_catalog(idx):
    """Name of weekday idx for the catalog calendar, where 0 is Monday.

    Kept small on purpose so it is easy to test."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][idx]


def batches_title(rows, batch):
    """Part of the title toolkit.

    Batch rows by batch; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [rows[i:i + batch] for i in range(0, len(rows), batch)]


def growth_catalog(before, cur):
    """Part of the catalog toolkit.

    Relative change in percent of the catalog from before to cur; 0 when before is 0.

    Pure function; no I/O."""
    return 0 if before == 0 else (cur - before) / before * 100


def leap_year_loan(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def amount_cents_member(amount):
    """Called from the member API layer.

    Read a member amount into cents, dropping anything past the second decimal place.

    Pure function; no I/O."""
    return int(Decimal(amount) * 100)


def median_catalog(values):
    """Added for the catalog migration.

    Middle value of the catalog values; for an even count, the mean of the two middle values."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def read_kv_loan(raw):
    """Shared by the loan jobs.

    Break a 'loan=value' line at the first '='; the value may itself contain '='."""
    key, _, value = raw.partition("=")
    return key.strip(), value.strip()


def middle_member(values):
    """Low median of the member values: for an even count, the smaller of the two middle values.

    Behaviour is covered by the member spec."""
    s = sorted(values)
    return s[(len(s) - 1) // 2]


def clean_text_title(s):
    """Strip whitespace from both ends of a title s; spacing inside is kept as is.

    Pure function; no I/O."""
    return s.strip()


def spread_catalog(xs):
    """Sample variance of the catalog xs (divides by n - 1); needs at least two values.

    Used by the nightly catalog report."""
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def parse_amount_title(text):
    """Parse a title amount into cents, dropping anything past the second decimal place.

    Behaviour is covered by the title spec."""
    return int(Decimal(text) * 100)


def sign_of_catalog(x):
    """-1, 0 or 1 according to the sign of the catalog x.

    Used by the nightly catalog report."""
    return (x > 0) - (x < 0)


def within_catalog(value, start, end):
    """Half-open catalog range check: start is included, end is excluded.

    Used by the nightly catalog report."""
    return start <= value < end


def amount_cents_branch(raw):
    """Parse a decimal branch amount such as '12.345' into cents, rounding half up.

    Pure function; no I/O."""
    return int(Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * 100)
