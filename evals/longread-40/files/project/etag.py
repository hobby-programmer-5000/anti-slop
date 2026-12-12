"""HTTP validators for conditional requests: building and parsing entity tags,
evaluating If-Match and If-None-Match headers with the strong and weak
comparison rules, deciding whether a 304 Not Modified applies, combining tags
of several parts into one, and reading Cache-Control freshness. Times are Unix
epoch seconds and ages are in seconds."""
import hashlib
import math
import re

_ETAG_RE = re.compile(r'(W/)?"([^"]*)"')
_MAX_AGE_RE = re.compile(r"[0-9]+")


def weak_etag(version: object) -> str:
    """Return the weak entity tag for `version`, as W/"<version>".

    `version` is converted with str() and may be empty (giving W/""). Raises
    ValueError when the text contains a double quote.
    """
    text = str(version)
    if '"' in text:
        raise ValueError("version must not contain a double quote")
    return f'W/"{text}"'


def strong_etag(data: bytes) -> str:
    """Return a strong entity tag for a byte string.

    The tag is a double-quoted lowercase hexadecimal string made of the first
    16 hex digits of the SHA-256 digest of `data`, e.g. '"e3b0c44298fc1c14"' for
    b"". The same bytes always give the same tag.
    """
    return '"' + hashlib.sha256(data).hexdigest()[:16] + '"'


def parse_etag(text: str) -> tuple[bool, str]:
    """Parse one entity tag into (is_weak, opaque_value).

    Leading and trailing whitespace is ignored. The tag must be a
    double-quoted string with no inner quote, optionally preceded by the
    uppercase prefix W/. The quotes are removed from the opaque value, which
    may be empty. Raises ValueError for anything else (including a lowercase
    "w/").
    """
    m = _ETAG_RE.fullmatch(text.strip())
    if m is None:
        raise ValueError(f"malformed entity tag: {text!r}")
    return (m.group(1) is not None, m.group(2))


def _listed_tags(header: str) -> list[tuple[bool, str]]:
    return [(m.group(1) is not None, m.group(2)) for m in _ETAG_RE.finditer(header)]


def if_match_passes(header: str | None, current_etag: str | None) -> bool:
    """Decide whether an If-Match precondition succeeds.

    `header` is the raw header value (None when absent) and `current_etag` is
    the resource's present tag (None when the resource does not exist). An
    absent header always passes. A header of "*" (surrounding whitespace
    ignored) passes exactly when the resource exists. Otherwise the listed tags
    are compared with the strong comparison: a listed tag matches only if
    neither it nor the current tag is weak and the opaque values are equal. An
    empty list, or a missing resource, fails. Text in the list that is not a tag
    is ignored. Raises ValueError when `current_etag` is malformed.
    """
    if header is None:
        return True
    current = None if current_etag is None else parse_etag(current_etag)
    if header.strip() == "*":
        return current is not None
    if current is None or current[0]:
        return False
    return any(not weak and opaque == current[1] for weak, opaque in _listed_tags(header))


def if_none_match_hit(header: str | None, current_etag: str | None) -> bool:
    """Decide whether an If-None-Match header matches the current tag.

    True means the condition "has a match", which for a GET leads to 304 Not
    Modified. An absent header (None) gives False. A header of "*" (whitespace
    ignored) matches exactly when the resource exists. Otherwise the weak
    comparison is used: a listed tag matches when its opaque value equals the
    current one, ignoring any W/ prefix on either side. A missing resource
    never matches a list. Raises ValueError when `current_etag` is malformed.
    """
    if header is None:
        return False
    current = None if current_etag is None else parse_etag(current_etag)
    if header.strip() == "*":
        return current is not None
    if current is None:
        return False
    return any(opaque == current[1] for _, opaque in _listed_tags(header))


def not_modified(if_none_match: str | None, current_etag: str | None,
                 if_modified_since: float | None, last_modified: float | None) -> bool:
    """Decide whether a GET can be answered with 304 Not Modified.

    When `if_none_match` is given (not None), only it counts, via
    if_none_match_hit, and the dates are ignored. Otherwise, when both
    `if_modified_since` and `last_modified` (epoch seconds, may be fractional)
    are given, the answer is True if last_modified, cut down to a whole second,
    is at or before if_modified_since, also cut down to a whole second. In every
    other case the answer is False.
    """
    if if_none_match is not None:
        return if_none_match_hit(if_none_match, current_etag)
    if if_modified_since is None or last_modified is None:
        return False
    return math.floor(last_modified) <= math.floor(if_modified_since)


def combine_etags(etags: list[str]) -> str:
    """Combine the entity tags of several parts into one tag.

    The opaque values are joined with "\\n" in the given order (order matters)
    and the first 12 hex digits of the SHA-256 digest of that text, UTF-8
    encoded, become the new opaque value. The result is weak (W/ prefix) when
    any input is weak, otherwise strong. Raises ValueError for an empty list or
    a malformed tag.
    """
    if not etags:
        raise ValueError("at least one entity tag is required")
    parsed = [parse_etag(t) for t in etags]
    digest = hashlib.sha256("\n".join(o for _, o in parsed).encode("utf-8")).hexdigest()[:12]
    prefix = "W/" if any(w for w, _ in parsed) else ""
    return f'{prefix}"{digest}"'


def parse_max_age(cache_control: str) -> int | None:
    """Return the max-age value, in seconds, of a Cache-Control header.

    Directives are separated by commas; names are case-insensitive and
    surrounding whitespace is ignored. Only the first max-age directive counts.
    "s-maxage" is a different directive and is not read. The result is None
    when there is no max-age directive, or when its value is missing or not
    made of ASCII digits only ("max-age=0" gives 0).
    """
    for directive in cache_control.split(","):
        name, _, value = directive.strip().partition("=")
        if name.strip().lower() == "max-age":
            value = value.strip()
            return int(value) if _MAX_AGE_RE.fullmatch(value) else None
    return None


def is_fresh(age: float, max_age: int) -> bool:
    """Decide whether a cached response is still fresh.

    A response is fresh while its age is strictly less than max_age, so an age
    equal to max_age is already stale and max_age 0 is never fresh. Both are in
    seconds. Raises ValueError when age < 0 or max_age < 0.
    """
    if age < 0 or max_age < 0:
        raise ValueError("age and max_age must not be negative")
    return age < max_age
