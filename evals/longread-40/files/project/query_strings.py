"""URL query-string handling: decoding a query into ordered parameters,
building and canonically sorting query strings, removing or merging parameters,
interpreting boolean and comma-separated values, and splitting or extending
URLs. Parameters keep their order, and a key may repeat. Encoding is UTF-8
percent-encoding."""
from urllib.parse import quote, unquote_plus

_TRUE_WORDS = frozenset({"1", "true", "yes", "on"})
_FALSE_WORDS = frozenset({"0", "false", "no", "off", ""})


def _pairs(qs: str) -> list[tuple[str, str]]:
    if qs.startswith("?"):
        qs = qs[1:]
    out = []
    for piece in qs.split("&"):
        if not piece:
            continue
        raw_key, _, raw_value = piece.partition("=")
        if not raw_key:
            continue
        out.append((unquote_plus(raw_key), unquote_plus(raw_value)))
    return out


def parse_query(qs: str) -> dict[str, list[str]]:
    """Decode a query string into {key: [values]}.

    One leading "?" is ignored. Pairs are separated by "&" and split at the
    first "=". Empty pieces and pieces with an empty key are skipped; a key
    without "=" gets the value "". "+" decodes to a space and %XX sequences are
    decoded as UTF-8. Keys appear in order of first occurrence and each key's
    values keep their order, so "a=1&b=2&a=3" gives {"a": ["1", "3"], "b": ["2"]}.
    """
    result: dict[str, list[str]] = {}
    for key, value in _pairs(qs):
        result.setdefault(key, []).append(value)
    return result


def build_query(pairs: list[tuple[str, object]]) -> str:
    """Encode (key, value) pairs as a query string, without a leading "?".

    Pair order is kept. Keys and values are percent-encoded as UTF-8 with only
    the unreserved characters (letters, digits, "-", ".", "_", "~") left
    as-is, so a space becomes "%20" (never "+"). A value may be a str, an int
    or a bool (written "true" or "false"); a value of None drops the whole
    pair. Any other value type raises TypeError. No pairs gives "".
    """
    pieces = []
    for key, value in pairs:
        if value is None:
            continue
        if isinstance(value, bool):
            text = "true" if value else "false"
        elif isinstance(value, (str, int)):
            text = str(value)
        else:
            raise TypeError(f"unsupported value type: {type(value).__name__}")
        pieces.append(f"{quote(key, safe='')}={quote(text, safe='')}")
    return "&".join(pieces)


def sort_query(qs: str) -> str:
    """Return `qs` re-encoded with its pairs ordered by key.

    Keys are compared as plain strings (code point order, so "B" comes before
    "a"). Pairs that share a key keep their original relative order. The result
    is encoded like build_query and has no leading "?". Empty pieces are
    dropped and a key without "=" becomes "key=".
    """
    return build_query(sorted(_pairs(qs), key=lambda kv: kv[0]))


def drop_params(qs: str, names: list[str]) -> str:
    """Return `qs` without every pair whose decoded key is in `names`.

    Key matching is case-sensitive. The remaining pairs keep their order and
    are re-encoded like build_query (no leading "?"). A query that loses every
    pair gives "".
    """
    banned = set(names)
    return build_query([kv for kv in _pairs(qs) if kv[0] not in banned])


def get_first(params: dict[str, list[str]], key: str, default: str | None = None) -> str | None:
    """Return the first value of `key` in a parse_query-style mapping.

    Returns `default` when the key is missing or its value list is empty. An
    empty-string value is a real value and is returned as-is.
    """
    values = params.get(key)
    if not values:
        return default
    return values[0]


def parse_bool_param(text: str) -> bool:
    """Interpret a parameter value as a boolean.

    "1", "true", "yes" and "on" (any letter case, surrounding whitespace
    ignored) give True; "0", "false", "no", "off" and the empty string give
    False. Anything else raises ValueError.
    """
    word = text.strip().lower()
    if word in _TRUE_WORDS:
        return True
    if word in _FALSE_WORDS:
        return False
    raise ValueError(f"not a boolean: {text!r}")


def merge_queries(base: str, override: str) -> str:
    """Merge two query strings, letting `override` win per key.

    Every key present in `override` loses all of its values from `base` and
    takes all of its values from `override` instead, placed where the key first
    appeared in `base`. Keys only in `override` follow, in their order of first
    appearance. Other `base` pairs keep their order. The result is encoded like
    build_query.
    """
    new_values = parse_query(override)
    out: list[tuple[str, object]] = []
    written = set()
    for key, value in _pairs(base):
        if key not in new_values:
            out.append((key, value))
        elif key not in written:
            written.add(key)
            out.extend((key, v) for v in new_values[key])
    for key, values in new_values.items():
        if key not in written:
            out.extend((key, v) for v in values)
    return build_query(out)


def parse_csv_param(value: str) -> list[str]:
    """Split a comma-separated parameter value into items.

    Items are separated by ",", stripped of surrounding whitespace, and
    dropped when empty, so " a, ,b,," gives ["a", "b"]. "" gives []. Order and
    repeated items are kept.
    """
    return [item.strip() for item in value.split(",") if item.strip()]


def split_url(url: str) -> tuple[str, str, str]:
    """Split a URL into (base, query, fragment).

    The fragment is everything after the first "#" (without it). The query is
    everything after the first "?" in the text before that "#" (without the
    "?"), so a "?" that follows the "#" belongs to the fragment. Missing parts
    are "". A URL ending in "?" has the query "".
    """
    head, _, fragment = url.partition("#")
    base, _, query = head.partition("?")
    return (base, query, fragment)


def append_param(url: str, key: str, value: str) -> str:
    """Return `url` with one more key=value pair added to its query.

    The pair is percent-encoded like build_query and goes after the existing
    query, which is kept character for character. The separator is "?" when
    the URL has no query text (including a bare trailing "?" that is
    already present, which is then not repeated) and "&" otherwise. A fragment
    stays at the end.
    """
    base, query, fragment = split_url(url)
    pair = build_query([(key, value)])
    joined = f"{query}&{pair}" if query else pair
    tail = f"#{fragment}" if "#" in url else ""
    return f"{base}?{joined}{tail}"
