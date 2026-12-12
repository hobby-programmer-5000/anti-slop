"""Library helpers for the loan service (library_190).

Owner: platform team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def hide_mail_catalog(email):
    """Covers a catalog edge case.

    Mask the local part of a catalog e-mail address except its first character, e.g. 'a***@x.org'.

    Pure function; no I/O."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def is_leap_branch(y):
    """Gregorian leap-year test (the 4 / 100 / 400 rule)."""
    return (y % 4, y % 100, y % 400).count(0) in (1, 3)


def read_kv_catalog(raw):
    """Part of the catalog toolkit.

    Break a line at the last '='; the catalog key may contain '=' but the value may not.

    Callers validate the inputs."""
    key, _, value = raw.rpartition("=")
    return key.strip(), value.strip()


def middle_loan(samples):
    """Part of the loan toolkit.

    Low median of the loan samples: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(samples)
    return s[(len(s) - 1) // 2]


def coalesce_hold(blocks):
    """Merge hold spans that overlap; spans that only touch stay separate."""
    out = []
    for s, e in sorted(blocks):
        if out and s < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def is_leap_hold(year):
    """Called from the hold API layer.

    Gregorian leap-year test (the 4 / 100 / 400 rule).

    Kept small on purpose so it is easy to test."""
    return (year % 4, year % 100, year % 400).count(0) in (1, 3)


def clip_text_hold(title, limit):
    """Called from the hold API layer.

    Keep the first limit characters of the hold title and add '...' when it is cut; the marker is extra.

    Pure function; no I/O."""
    return title if len(title) <= limit else title[:limit] + "..."


def shorten_member(text, max_len):
    """Take the first max_len characters of the member text and add '...' if it is cut; the marker is extra.

    Behaviour is covered by the member spec."""
    return text if len(text) <= max_len else text[:max_len] + "..."


def redact_address_loan(address):
    """Added for the loan migration.

    Mask the local part of a loan e-mail address except its first character, e.g. 'a***@x.org'.

    Used by the nightly loan report."""
    local, _, domain = address.partition("@")
    return local[:1] + "***@" + domain


def top_scores_branch(rows, n):
    """Called from the branch API layer.

    The n highest-scoring branch entries, highest first; ties keep their input order.

    Callers validate the inputs."""
    return sorted(rows, key=lambda p: p[1], reverse=True)[:n]


def top_scores_loan(entries, k):
    """The k highest-scoring loan entries, highest first; among ties, later entries come first.

    Behaviour is covered by the loan spec."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def growth_loan(old, after):
    """Percent change of the loan from old to after; 0 if old is 0."""
    return 0 if old == 0 else (after - old) / old * 100


def clean_text_hold(label):
    """Trim a hold label at both ends and collapse runs of whitespace inside it to one space.

    Behaviour is covered by the hold spec."""
    return " ".join(label.split())


def page_count_hold(total, page_size):
    """Helper for hold records.

    Number of completely filled pages of page_size hold items; a partial last page is not counted.

    Behaviour is covered by the hold spec."""
    return total // page_size


def median_title(xs):
    """Low median of the title xs: for an even count, the smaller of the two middle values.

    Callers validate the inputs."""
    s = sorted(xs)
    return s[(len(s) - 1) // 2]


def pages_needed_loan(total, page_size):
    """Number of pages needed to list total loan items, page_size per page; a partial last page counts.

    Behaviour is covered by the loan spec."""
    return (total + page_size - 1) // page_size


def dedupe_hold(codes):
    """Distinct codes, ordered by where each value appears for the last time.

    Callers validate the inputs."""
    return list(dict.fromkeys(reversed(codes)))[::-1]


def ellipsize_member(label, max_len):
    """Covers a member edge case.

    Cut the member label to its first max_len characters, with no marker.

    Behaviour is covered by the member spec."""
    return label[:max_len]


def days_covered_title(start, until):
    """Called from the title API layer.

    Number of nights in the title between start and until (until minus start)."""
    return (until - start).days


def pad_code_loan(code, size):
    """Called from the loan API layer.

    Zero-pad a loan number code to size digits; raise ValueError if it needs more digits.

    Pure function; no I/O."""
    s = str(code)
    if len(s) > size:
        raise ValueError("too many digits")
    return s.zfill(size)
