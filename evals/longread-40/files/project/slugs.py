"""URL slug generation and headline-style title casing.

Slugs are lower-case ASCII words made of letters and digits joined by a single separator
(a hyphen by default). The module turns free text into slugs, keeps slugs unique and short, takes
them apart again, and applies a title-casing rule to words. Accents are folded to their
base letters; characters with no ASCII form are treated as separators.
"""

import re
import unicodedata

SMALL_WORDS = frozenset(
    "a an and as at but by for in nor of on or the to up via vs".split()
)
_NUMERIC_TAIL = re.compile(r"(.+)-([1-9][0-9]*)\Z")


def _words(text):
    folded = unicodedata.normalize("NFKD", text)
    ascii_text = "".join(c for c in folded if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", ascii_text.lower())


def slugify(text, max_length=None, separator="-"):
    """Turn text into a slug.

    Text is accent-folded (NFKD, combining marks dropped) and lower-cased; every run of characters
    other than ASCII letters and digits becomes one separator, and none is left at either end. If
    max_length is given the result is cut to at most that many characters and any separator left
    at the cut end is removed (the cut may fall inside a word). Text with no letters or digits
    gives "". max_length below 1 raises ValueError.
    """
    if max_length is not None and max_length < 1:
        raise ValueError("max_length must be at least 1")
    slug = separator.join(_words(text))
    if max_length is not None:
        slug = slug[:max_length].rstrip(separator)
    return slug


def unique_slug(slug, existing, separator="-"):
    """Return slug if it is not in existing, else the first free "<slug><separator><n>".

    n counts up from 2 (the plain slug counts as number 1). Comparison is exact and
    case-sensitive. existing may be any container supporting "in" and is not modified.
    """
    if slug not in existing:
        return slug
    n = 2
    while "%s%s%d" % (slug, separator, n) in existing:
        n += 1
    return "%s%s%d" % (slug, separator, n)


def truncate_slug(slug, max_length, separator="-"):
    """Shorten a slug to at most max_length characters, keeping whole segments.

    The slug is returned unchanged if it already fits. Otherwise it is cut at the last separator
    that lies at index max_length or earlier, so a slug whose separator sits exactly after
    max_length characters keeps that whole segment. If the first segment alone is longer than
    max_length it is cut hard at max_length characters. max_length below 1 raises ValueError.
    """
    if max_length < 1:
        raise ValueError("max_length must be at least 1")
    if len(slug) <= max_length:
        return slug
    cut = slug.rfind(separator, 0, max_length + 1)
    if cut <= 0:
        return slug[:max_length]
    return slug[:cut]


def is_valid_slug(text):
    """Return True if text is a non-empty slug in the default form.

    Valid slugs are one or more groups of lower-case ASCII letters or digits joined by single
    hyphens, with no hyphen at the start or end. Underscores, capitals, spaces and the empty string
    are invalid.
    """
    return re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", text) is not None


def title_case(text, small_words=SMALL_WORDS):
    """Apply headline casing to text, splitting on single spaces.

    The first and last word are always capitalised. A word found in small_words (compared in lower
    case) stays lower case in the middle, except directly after a word ending in ":" which starts
    a new clause. Other words get an upper-case first letter and a lower-case remainder, except an
    all-capitals word of two or more letters (an acronym), which is kept. Hyphenated words are
    handled part by part with the same rule, but only the first part of a first or last word is
    forced to upper case. Runs of spaces are kept as empty words. "" gives "".
    """
    words = text.split(" ")
    out = []
    for i, word in enumerate(words):
        edge = i == 0 or i == len(words) - 1 or (i > 0 and words[i - 1].endswith(":"))
        parts = word.split("-")
        done = []
        for j, part in enumerate(parts):
            if len(part) > 1 and part.isupper():
                done.append(part)
            elif part.lower() in small_words and not (edge and j == 0):
                done.append(part.lower())
            else:
                done.append(part[:1].upper() + part[1:].lower())
        out.append("-".join(done))
    return " ".join(out)


def slug_to_title(slug):
    """Turn a slug back into a title: hyphens and underscores become spaces, then title_case.

    Repeated or edge separators produce empty words that are dropped first, so the result has
    single spaces and no leading or trailing space. "" gives "".
    """
    words = [w for w in re.split(r"[-_]+", slug) if w]
    return title_case(" ".join(words))


def split_numeric_suffix(slug):
    """Split a "-<n>" counter off the end of a slug, returning (base, n) or (slug, None).

    n is a positive integer written without leading zeros, so "post-007" and "post-0" have no
    suffix, and the base must be non-empty, so "-5" and "5" have none either. Only the last group
    counts: "a-2-3" gives ("a-2", 3).
    """
    m = _NUMERIC_TAIL.match(slug)
    if not m:
        return slug, None
    return m.group(1), int(m.group(2))


def slug_path(*parts):
    """Join parts into a slash-separated slug path.

    Each part is passed through slugify; parts that become empty are skipped. There is no leading
    or trailing slash and no parts gives "". A part's own slashes are separators, so "a/b" becomes
    "a-b".
    """
    return "/".join(s for s in (slugify(p) for p in parts) if s)


def common_slug_prefix(slugs, separator="-"):
    """Return the longest run of leading segments shared by all slugs, joined by separator.

    Segments are compared whole, so "apple" and "apricot" share nothing. An empty input or no
    shared first segment gives "". A single slug returns itself. Duplicate and equal slugs are
    fine.
    """
    split = [s.split(separator) for s in slugs]
    if not split:
        return ""
    shared = []
    for column in zip(*split):
        if any(seg != column[0] for seg in column):
            break
        shared.append(column[0])
    return separator.join(shared) if shared and shared != [""] else ""
