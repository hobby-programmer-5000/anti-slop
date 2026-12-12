"""Pagination arithmetic for list endpoints: page boundaries, page counts, opaque
offset cursors and compact page-number windows for navigation bars. Items are
addressed by zero-based indices; pages are numbered from 1 unless a function
says otherwise."""
import re

_CURSOR_RE = re.compile(r"o([0-9a-f]+)\.([0-9a-f]+)")


def page_bounds(page: int, size: int) -> tuple[int, int]:
    """Return the [start, stop) item indices of page `page`.

    Pages are numbered from 1, so page 1 with size 10 is (0, 10). The stop
    index is not clipped to any collection length. Raises ValueError when
    page < 1 or size < 1.
    """
    if page < 1 or size < 1:
        raise ValueError("page and size must both be at least 1")
    return ((page - 1) * size, page * size)


def page_count(total: int, size: int) -> int:
    """Return how many pages are needed for `total` items at `size` per page.

    The result is rounded up; 0 items need 0 pages, 1 item needs 1 page.
    Raises ValueError when total < 0 or size < 1.
    """
    if total < 0 or size < 1:
        raise ValueError("total must be >= 0 and size >= 1")
    return -(-total // size)


def page_of_index(index: int, size: int) -> int:
    """Return the page number (numbered from 1) holding the zero-based item `index`.

    With size 10, indices 0..9 are on page 1 and index 10 is on page 2.
    Raises ValueError when index < 0 or size < 1.
    """
    if index < 0 or size < 1:
        raise ValueError("index must be >= 0 and size >= 1")
    return index // size + 1


def last_page_size(total: int, size: int) -> int:
    """Return the number of items on the final page.

    A final page that is exactly full reports `size`, not 0. When total is 0
    there is no page and the result is 0. Raises ValueError when total < 0 or
    size < 1.
    """
    if total < 0 or size < 1:
        raise ValueError("total must be >= 0 and size >= 1")
    if total == 0:
        return 0
    return total % size or size


def next_offset(offset: int, size: int, total: int) -> int | None:
    """Return the zero-based offset of the page after the one starting at `offset`.

    The result is offset + size, or None when that offset is at or beyond
    `total` (there is no further item). Raises ValueError when offset < 0,
    size < 1 or total < 0.
    """
    if offset < 0 or size < 1 or total < 0:
        raise ValueError("offset >= 0, size >= 1 and total >= 0 are required")
    following = offset + size
    return following if following < total else None


def prev_offset(offset: int, size: int) -> int | None:
    """Return the offset of the page before the one starting at `offset`.

    Returns None when offset is 0. An offset smaller than `size` steps back to
    0 rather than going negative; otherwise the result is offset - size.
    Raises ValueError when offset < 0 or size < 1.
    """
    if offset < 0 or size < 1:
        raise ValueError("offset must be >= 0 and size >= 1")
    if offset == 0:
        return None
    return offset - size if offset > size else 0


def encode_cursor(offset: int, size: int) -> str:
    """Encode an offset and page size as an opaque cursor string.

    The format is "o<offset>.<size>" with both numbers in lowercase hexadecimal
    without padding, e.g. encode_cursor(255, 20) == "off.14". Raises
    ValueError when offset < 0 or size < 1.
    """
    if offset < 0 or size < 1:
        raise ValueError("offset must be >= 0 and size >= 1")
    return f"o{offset:x}.{size:x}"


def decode_cursor(cursor: str) -> tuple[int, int]:
    """Decode a cursor produced by encode_cursor into (offset, size).

    The whole string must match the format exactly (lowercase hexadecimal, no
    spaces). Raises ValueError for any other text, and when the decoded size
    is 0.
    """
    m = _CURSOR_RE.fullmatch(cursor)
    if m is None:
        raise ValueError("malformed cursor")
    offset, size = int(m.group(1), 16), int(m.group(2), 16)
    if size < 1:
        raise ValueError("cursor size must be at least 1")
    return (offset, size)


def page_window(current: int, total_pages: int, width: int) -> list[int]:
    """Return the page numbers to show in a navigation bar.

    The list holds min(width, total_pages) consecutive page numbers (numbered
    from 1) that include `current`. `current` is first limited to the range
    1..total_pages. The window is shifted, not shrunk, to stay inside
    1..total_pages. For an even width the extra page lies before `current`
    (width 4, current 5 gives [3, 4, 5, 6]). total_pages == 0 gives [].
    Raises ValueError when total_pages < 0 or width < 1.
    """
    if total_pages < 0 or width < 1:
        raise ValueError("total_pages must be >= 0 and width >= 1")
    if total_pages == 0:
        return []
    shown = min(width, total_pages)
    here = min(max(current, 1), total_pages)
    first = here - shown // 2
    first = min(first, total_pages - shown + 1)
    first = max(first, 1)
    return list(range(first, first + shown))


def range_label(page: int, size: int, total: int) -> str:
    """Return a human label such as "11-20 of 45" for page `page`.

    Numbers are one-based and inclusive at both ends; the last number is
    clipped to `total` ("41-45 of 45"). A page that starts at or beyond
    `total` gives "0 of <total>". Raises ValueError when page < 1, size < 1
    or total < 0.
    """
    if total < 0:
        raise ValueError("total must be >= 0")
    start, stop = page_bounds(page, size)
    if start >= total:
        return f"0 of {total}"
    return f"{start + 1}-{min(stop, total)} of {total}"
