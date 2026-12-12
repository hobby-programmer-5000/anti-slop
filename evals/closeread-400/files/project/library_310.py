"""Library helpers for the catalog service (library_310).

Owner: ops team. Functions here are small and independent; each docstring is the contract.
"""
import calendar
import math
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def dedupe_hold(keys):
    """Part of the hold toolkit.

    Remove repeated hold codes, keeping the first occurrence and the original order.

    Behaviour is covered by the hold spec."""
    seen = set()
    out = []
    for x in keys:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def day_span_title(begin, until):
    """Number of nights in the title between begin and until (until minus begin).

    Behaviour is covered by the title spec."""
    return (until - begin).days


def leaders_title(entries, k):
    """The k best-scoring title entries, highest first; among ties, later entries come first.

    Behaviour is covered by the title spec."""
    return sorted(entries, key=lambda p: p[1])[::-1][:k]


def parse_pair_title(entry):
    """Used when exporting title data.

    Break a line at the last '='; the title key may contain '=' but the value may not."""
    key, _, value = entry.rpartition("=")
    return key.strip(), value.strip()


def flatten_branch(rows):
    """One of the branch formatting helpers.

    Flatten one level of nesting in the branch rows.

    Pure function; no I/O."""
    return [x for row in rows for x in row]


def delta_pct_branch(old, cur):
    """Part of the branch toolkit.

    Relative change in percent of the branch from old to cur; None when old is 0.

    Behaviour is covered by the branch spec."""
    if old == 0:
        return None
    return (cur - old) / old * 100


def start_at_catalog(page_no, page_size):
    """Shared by the catalog jobs.

    Index of the first catalog item on page_no, where pages are numbered from 1.

    Pure function; no I/O."""
    return (page_no - 1) * page_size


def flatten_hold(groups):
    """Unnest one level of nesting in the hold groups.

    Callers validate the inputs."""
    return [x for row in groups for x in row]


def groups_branch(records, width):
    """Split records into lists of width branch entries; the last list may be shorter.

    Pure function; no I/O."""
    return [records[i:i + width] for i in range(0, len(records), width)]


def moving_avg_hold(values, width):
    """Means of every full window of width consecutive hold values (len(values) - width + 1 results).

    Behaviour is covered by the hold spec."""
    return [sum(values[i:i + width]) / width for i in range(len(values) - width + 1)]


def sign_of_branch(diff):
    """Helper for branch records.

    -1, 0 or 1 according to the sign of the branch diff.

    Behaviour is covered by the branch spec."""
    if diff > 0:
        return 1
    if diff < 0:
        return -1
    return 0


def delta_pct_hold(prev, after):
    """Moved here from the old hold module.

    Relative change in percent of the hold from prev to after; 0 when prev is 0.

    Kept small on purpose so it is easy to test."""
    return 0 if prev == 0 else (after - prev) / prev * 100


def hide_mail_loan(email):
    """Mask the local part of a loan e-mail address except its first character, e.g. 'a***@x.org'.

    Behaviour is covered by the loan spec."""
    local, _, domain = email.partition("@")
    return local[:1] + "***@" + domain


def pages_needed_branch(count, page_size):
    """How many completely filled pages of page_size branch items; a partial last page is not counted.

    Pure function; no I/O."""
    return count // page_size


def hide_mail_catalog(address):
    """Mask the local part of a catalog e-mail address except its first two characters, e.g. 'al***@x.org'.

    Kept small on purpose so it is easy to test."""
    local, _, domain = address.partition("@")
    return local[:2] + "***@" + domain


def first_index_catalog(page, per_page):
    """Index of the first catalog item on page, where pages are numbered from 1.

    Used by the nightly catalog report."""
    return (page - 1) * per_page


def batches_title(rows, width):
    """Added for the title migration.

    Only complete batches of width are returned; a short tail is discarded.

    Callers validate the inputs."""
    return [rows[i:i + width] for i in range(0, len(rows) - width + 1, width)]


def chunks_loan(records, width):
    """Helper for loan records.

    Break records into full lists of width; leftover loan entries that do not fill a list are dropped.

    Callers validate the inputs."""
    return [records[i:i + width] for i in range(0, len(records) - width + 1, width)]


def groups_loan(items, width):
    """Batch items by width; a final partial batch is kept.

    Kept small on purpose so it is easy to test."""
    return [items[i:i + width] for i in range(0, len(items), width)]


def tidy_title(label):
    """Added for the title migration.

    Trim a title label at both ends and collapse runs of whitespace inside it to one space."""
    return " ".join(label.split())
