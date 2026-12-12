"""Parsing, ordering and bumping of semantic version strings (MAJOR.MINOR.PATCH[-pre][+build]).

Versions are handled as strings at the API boundary and as 5-tuples
(major, minor, patch, prerelease, build) internally, where prerelease and build are tuples of
identifier strings. Ordering follows the semantic versioning rules: build metadata is ignored and a
prerelease sorts before the release it belongs to. Range helpers cover the caret and tilde forms.
"""

from functools import cmp_to_key
import re

_CORE = re.compile(r"v?(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-([0-9A-Za-z.-]+))?(?:\+([0-9A-Za-z.-]+))?\Z")


def parse(version):
    """Split a version string into (major, minor, patch, prerelease, build).

    Surrounding whitespace and one leading "v" are accepted. Numbers have no leading zeros ("0" is fine). prerelease and build
    are tuples of dot-separated identifiers, () when absent. Identifiers must be non-empty, and a
    numeric prerelease identifier must not have leading zeros. Anything else raises ValueError.
    """
    m = _CORE.match(version.strip() if isinstance(version, str) else "")
    if not m:
        raise ValueError("invalid version: %r" % (version,))
    pre = tuple(m.group(4).split(".")) if m.group(4) else ()
    build = tuple(m.group(5).split(".")) if m.group(5) else ()
    for ident in pre + build:
        if not ident:
            raise ValueError("empty identifier in %r" % (version,))
    for ident in pre:
        if ident.isdigit() and len(ident) > 1 and ident[0] == "0":
            raise ValueError("leading zero in prerelease of %r" % (version,))
    return int(m.group(1)), int(m.group(2)), int(m.group(3)), pre, build


def _pre_key(ident):
    return (0, int(ident), "") if ident.isdigit() else (1, 0, ident)


def compare(a, b):
    """Return -1, 0 or 1 as version a is lower than, equal to, or higher than b.

    Major, minor and patch compare numerically. A version with a prerelease is lower than the same
    core without one. Prerelease identifiers compare left to right: numeric ones numerically and
    lower than alphanumeric ones, alphanumeric ones in ASCII order; when all shared identifiers are
    equal the shorter list is lower. Build metadata is ignored. Invalid input raises ValueError.
    """
    pa, pb = parse(a), parse(b)
    if pa[:3] != pb[:3]:
        return -1 if pa[:3] < pb[:3] else 1
    if pa[3:] == pb[3:]:
        return 0
    if not pa[3] or not pb[3]:
        return 1 if not pa[3] else -1
    ka = [_pre_key(i) for i in pa[3]]
    kb = [_pre_key(i) for i in pb[3]]
    return -1 if ka < kb else 1


def format_version(major, minor, patch, pre=(), build=()):
    """Build a version string from its parts, e.g. (1, 2, 3, ("rc", "1")) -> "1.2.3-rc.1".

    pre and build are sequences of identifier strings joined with dots. A negative number raises
    ValueError. Identifiers are not validated further.
    """
    if min(major, minor, patch) < 0:
        raise ValueError("version numbers must not be negative")
    text = "%d.%d.%d" % (major, minor, patch)
    if pre:
        text += "-" + ".".join(pre)
    if build:
        text += "+" + ".".join(build)
    return text


def bump(version, part):
    """Return the next version for part "major", "minor" or "patch"; build metadata is dropped.

    Normally the named number increases by one, lower numbers reset to 0 and the prerelease is
    cleared. A prerelease version is only promoted (prerelease cleared, numbers unchanged) when every
    number below the named part is already 0, and always for "patch": "2.0.0-rc.1" with "major"
    gives "2.0.0", "1.3.0-rc.1" with "minor" gives "1.3.0", "1.3.1-rc.1" with "minor" gives
    "1.4.0" and "1.2.4-rc.1" with "patch" gives "1.2.4". Any other part name raises ValueError.
    """
    major, minor, patch, pre, _ = parse(version)
    if part not in ("major", "minor", "patch"):
        raise ValueError("unknown part: %r" % (part,))
    promote = bool(pre) and {"major": minor == patch == 0, "minor": patch == 0, "patch": True}[part]
    if not promote:
        if part == "major":
            major, minor, patch = major + 1, 0, 0
        elif part == "minor":
            minor, patch = minor + 1, 0
        else:
            patch += 1
    return format_version(major, minor, patch)


def next_prerelease(version, tag="rc"):
    """Return the next prerelease of version for the given tag; build metadata is dropped.

    Without a prerelease the patch number is increased and "-<tag>.0" is added. With a prerelease
    of the exact form "<tag>.<n>" the number n is increased by one. With any other prerelease the
    core stays and the prerelease becomes "<tag>.0".
    """
    major, minor, patch, pre, _ = parse(version)
    if not pre:
        return format_version(major, minor, patch + 1, (tag, "0"))
    if len(pre) == 2 and pre[0] == tag and pre[1].isdigit():
        return format_version(major, minor, patch, (tag, str(int(pre[1]) + 1)))
    return format_version(major, minor, patch, (tag, "0"))


def satisfies_caret(version, base):
    """Return True if version matches ^base: at least base, below the next breaking version.

    The upper bound raises the left-most non-zero number of base: ^1.2.3 allows below 2.0.0,
    ^0.2.3 below 0.3.0, ^0.0.3 below 0.0.4, and ^0.0.0 below 0.0.1. The lower bound is inclusive and
    the upper bound exclusive. A version with a prerelease never matches. Invalid input raises
    ValueError.
    """
    v, b = parse(version), parse(base)
    if v[3]:
        return False
    lead = next((i for i in range(3) if b[i]), 2)
    upper = list(b[:3])
    upper[lead] += 1
    for i in range(lead + 1, 3):
        upper[i] = 0
    return compare(version, base) >= 0 and v[:3] < tuple(upper)


def satisfies_tilde(version, base):
    """Return True if version matches ~base: at least base and below the next minor version.

    ~1.2.3 means >=1.2.3 and <1.3.0 (lower bound inclusive, upper exclusive). A version with a
    prerelease never matches. Invalid input raises ValueError.
    """
    v, b = parse(version), parse(base)
    return not v[3] and compare(version, base) >= 0 and v[:2] == b[:2]


def sort_versions(versions, descending=False):
    """Return the version strings sorted by compare(), as a new list.

    Strings that compare equal (for example ones differing only in build metadata) keep their input
    order, also when descending is True. Invalid entries raise ValueError.
    """
    return sorted(versions, key=cmp_to_key(compare), reverse=descending)


def max_version(versions):
    """Return the highest version string of a non-empty iterable.

    Among equal versions the one that appears first is returned. An empty input raises ValueError.
    """
    best = None
    for v in versions:
        if best is None or compare(v, best) > 0:
            best = v
    if best is None:
        raise ValueError("no versions given")
    return best


def difference_level(a, b):
    """Name the most significant part in which two versions differ.

    Returns "major", "minor", "patch", "prerelease" (same core, different prerelease) or "none".
    Build metadata is ignored, so versions that differ only in build give "none".
    """
    pa, pb = parse(a), parse(b)
    for i, name in enumerate(("major", "minor", "patch")):
        if pa[i] != pb[i]:
            return name
    return "prerelease" if pa[3] != pb[3] else "none"
