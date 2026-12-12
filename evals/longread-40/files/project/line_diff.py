"""Line-based text differencing: splitting text into lines, an LCS-based diff
that yields edit operations, statistics and line numbers for those operations,
unified-diff hunk headers, a similarity ratio and reconstruction of either side
from a diff. Operations are (tag, line) pairs with tag ' ' (kept), '-' (only in
the old text) or '+' (only in the new text)."""
import re

_NEWLINE_RE = re.compile(r"\r\n|\r|\n")


def split_lines(text: str) -> list[str]:
    """Split `text` into lines without their terminators.

    Line terminators are "\\r\\n", "\\r" and "\\n". A terminator at the very end
    of the text does not start a further empty line, so "a\\nb\\n" and "a\\nb"
    both give ["a", "b"]. "" gives [], and "\\n" gives [""] (one empty line).
    """
    parts = _NEWLINE_RE.split(text)
    if parts[-1] == "":
        parts.pop()
    return parts


def common_prefix_len(a: list[str], b: list[str]) -> int:
    """Return how many leading lines are equal in `a` and `b`.

    Comparison is exact (case and whitespace matter). The result is at most
    min(len(a), len(b)); an empty list gives 0.
    """
    n = 0
    for x, y in zip(a, b):
        if x != y:
            break
        n += 1
    return n


def common_suffix_len(a: list[str], b: list[str]) -> int:
    """Return how many trailing lines are equal in `a` and `b`, without overlap.

    The suffix never reaches into the common prefix: for a == b == ["x"] the
    prefix takes the line and the suffix length is 0; for a == ["x", "x"] and
    b == ["x"] the prefix is 1 and the suffix is 0.
    """
    room = min(len(a), len(b)) - common_prefix_len(a, b)
    n = 0
    while n < room and a[-1 - n] == b[-1 - n]:
        n += 1
    return n


def _lcs_table(a: list[str], b: list[str]) -> list[list[int]]:
    # table[i][j] is the LCS length of a[i:] and b[j:]
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) - 1, -1, -1):
        for j in range(len(b) - 1, -1, -1):
            if a[i] == b[j]:
                table[i][j] = table[i + 1][j + 1] + 1
            else:
                table[i][j] = max(table[i + 1][j], table[i][j + 1])
    return table


def lcs_length(a: list[str], b: list[str]) -> int:
    """Return the length of the longest common subsequence of two line lists.

    Lines need not be adjacent, only in the same relative order. Either list
    being empty gives 0.
    """
    return _lcs_table(a, b)[0][0]


def diff_lines(a: list[str], b: list[str]) -> list[tuple[str, str]]:
    """Return the edit script turning `a` (old) into `b` (new).

    The script is a list of (tag, line) pairs in text order: ' ' for a line in
    both texts, '-' for a line only in `a`, '+' for a line only in `b`. The
    kept lines form a longest common subsequence. When a deletion and an
    insertion are equally good, the deletion comes first, so diffing ["x"]
    against ["y"] gives [('-', 'x'), ('+', 'y')]. Identical inputs give only
    ' ' pairs; two empty lists give [].
    """
    table = _lcs_table(a, b)
    ops = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            ops.append((" ", a[i]))
            i += 1
            j += 1
        elif table[i + 1][j] >= table[i][j + 1]:
            ops.append(("-", a[i]))
            i += 1
        else:
            ops.append(("+", b[j]))
            j += 1
    ops.extend(("-", line) for line in a[i:])
    ops.extend(("+", line) for line in b[j:])
    return ops


def diff_stats(ops: list[tuple[str, str]]) -> tuple[int, int, int]:
    """Return (added, removed, unchanged) counts for an edit script.

    Each '+' pair counts as added, each '-' pair as removed and each ' ' pair
    as unchanged. An empty script gives (0, 0, 0).
    """
    added = sum(1 for tag, _ in ops if tag == "+")
    removed = sum(1 for tag, _ in ops if tag == "-")
    return (added, removed, len(ops) - added - removed)


def hunk_header(old_start: int, old_count: int, new_start: int, new_count: int) -> str:
    """Return a unified-diff hunk header such as "@@ -3,2 +3,4 @@".

    `old_start` and `new_start` are zero-based indices of the first line the
    hunk covers; `old_count` and `new_count` are the number of lines on each
    side. The printed start is one-based (index + 1), except when the count is
    0, where the printed start is the index itself (the line before the
    hunk). A count of exactly 1 is printed without ",count". Raises ValueError
    when any argument is negative.
    """
    if min(old_start, old_count, new_start, new_count) < 0:
        raise ValueError("arguments must not be negative")

    def span(start: int, count: int) -> str:
        shown = start if count == 0 else start + 1
        return str(shown) if count == 1 else f"{shown},{count}"

    return f"@@ -{span(old_start, old_count)} +{span(new_start, new_count)} @@"


def changed_line_numbers(ops: list[tuple[str, str]]) -> tuple[list[int], list[int]]:
    """Return (removed_old_numbers, added_new_numbers) for an edit script.

    Numbers are one-based line numbers: the first list holds the position in
    the old text of every '-' pair, the second the position in the new text of
    every '+' pair, both ascending. ' ' pairs advance both counters, '-' only
    the old one, '+' only the new one.
    """
    old_no = new_no = 0
    removed, added = [], []
    for tag, _ in ops:
        if tag != "+":
            old_no += 1
        if tag != "-":
            new_no += 1
        if tag == "-":
            removed.append(old_no)
        elif tag == "+":
            added.append(new_no)
    return (removed, added)


def similarity_ratio(a: list[str], b: list[str]) -> float:
    """Return 2 * LCS / (len(a) + len(b)), rounded to 4 decimals.

    The ratio is 1.0 for identical lists and for two empty lists, and 0.0 when
    exactly one list is empty or no line is shared. Rounding is Python's
    round().
    """
    if not a and not b:
        return 1.0
    return round(2 * lcs_length(a, b) / (len(a) + len(b)), 4)


def reconstruct(ops: list[tuple[str, str]], side: str) -> list[str]:
    """Rebuild one side of an edit script as a list of lines.

    side == "old" returns the lines of ' ' and '-' pairs in order, side ==
    "new" returns those of ' ' and '+' pairs. Raises ValueError for any other
    `side`.
    """
    if side == "old":
        return [line for tag, line in ops if tag != "+"]
    if side == "new":
        return [line for tag, line in ops if tag != "-"]
    raise ValueError("side must be 'old' or 'new'")
