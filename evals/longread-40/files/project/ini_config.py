"""Reading, writing and querying INI-style configuration held in plain dictionaries.

A configuration is a dict mapping section names to dicts of key -> string value. Keys that appear
before the first section header live in the section named "" (the empty string). Key names are
case-insensitive and stored in lower case; section names keep their case. Nothing touches files.
"""

import re

_INLINE_COMMENT = re.compile(r"\s[;#]")
_TRUE = {"1", "yes", "true", "on"}
_FALSE = {"0", "no", "false", "off"}
_REF = re.compile(r"%\((\w+)\)s|%%")


def strip_inline_comment(value):
    """Remove a trailing comment from a value and strip trailing whitespace.

    A comment starts at the first ';' or '#' that is preceded by whitespace. A marker at the very
    start of the value, or glued to the previous character (as in "a#b"), is not a comment. Leading
    whitespace is kept.
    """
    m = _INLINE_COMMENT.search(value)
    return (value[:m.start()] if m else value).rstrip()


def parse_ini(text):
    """Parse INI text into {section: {key: value}}.

    Blank lines and lines whose first non-space character is ';' or '#' are skipped. "[name]" starts
    a section (whitespace around name is stripped; repeated sections merge). Other lines are
    "key = value" or "key: value", split at whichever of '=' and ':' comes first. Keys are lower
    cased, values are stripped and lose inline comments (see strip_inline_comment). A repeated key
    keeps its last value. The "" section is present only if it has keys. A line that is neither a
    section nor has a separator, an empty key, or an empty section name raises ValueError whose
    message starts with the 1-based line number.
    """
    config = {}
    current = ""
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line[0] in ";#":
            continue
        if line[0] == "[":
            if not line.endswith("]") or not line[1:-1].strip():
                raise ValueError("%d: bad section header" % number)
            current = line[1:-1].strip()
            config.setdefault(current, {})
            continue
        cuts = [p for p in (line.find("="), line.find(":")) if p >= 0]
        if not cuts or min(cuts) == 0 or not line[:min(cuts)].strip():
            raise ValueError("%d: expected key and value" % number)
        cut = min(cuts)
        config.setdefault(current, {})[line[:cut].strip().lower()] = strip_inline_comment(line[cut + 1:].strip())
    return config


def dump_ini(config):
    """Render a configuration as INI text.

    The "" section, if it has keys, comes first without a header. Other sections follow in dict
    order, each as "[name]" then "key = value" lines; sections are separated by one blank line and
    the text ends with a single newline. A section with no keys is still written. An empty
    configuration gives "".
    """
    ordered = sorted(config.items(), key=lambda item: item[0] != "")
    blocks = []
    for name, keys in ordered:
        lines = [] if name == "" else ["[%s]" % name]
        lines.extend("%s = %s" % (k, v) for k, v in keys.items())
        if lines:
            blocks.append("\n".join(lines))
    return "\n\n".join(blocks) + "\n" if blocks else ""


def get_int(config, section, key, default=None):
    """Return an integer option.

    Values starting with 0x or 0X (after an optional minus sign) are read as hexadecimal, anything
    else as decimal; surrounding whitespace is ignored. An unparsable value raises ValueError. When
    the section or key is missing, default is returned, or KeyError((section, key)) is raised if
    default is None. Key lookup is case-insensitive.
    """
    value = config.get(section, {}).get(key.lower())
    if value is None:
        if default is None:
            raise KeyError((section, key))
        return default
    text = value.strip()
    digits = text.lstrip("+-")
    return int(text, 16) if digits[:2].lower() == "0x" else int(text, 10)


def get_bool(config, section, key, default=False):
    """Return a boolean option, or default when the section or key is missing.

    Accepted spellings, ignoring case and surrounding whitespace, are 1/yes/true/on for True and
    0/no/false/off for False. Anything else, including the empty string, raises ValueError.
    """
    value = config.get(section, {}).get(key.lower())
    if value is None:
        return default
    word = value.strip().lower()
    if word in _TRUE:
        return True
    if word in _FALSE:
        return False
    raise ValueError("not a boolean: %r" % value)


def get_list(config, section, key, sep=","):
    """Return an option split on sep, with each item stripped and empty items dropped.

    A missing section or key gives []. Only the exact separator string splits; no quoting exists.
    """
    value = config.get(section, {}).get(key.lower(), "")
    return [item.strip() for item in value.split(sep) if item.strip()]


def merge_configs(base, override):
    """Return a new configuration where override's keys win over base's.

    Sections of base come first in their order, followed by sections only in override. Within a
    section the same applies to keys. Neither input is modified and no inner dict is shared.
    """
    merged = {name: dict(keys) for name, keys in base.items()}
    for name, keys in override.items():
        merged.setdefault(name, {}).update(keys)
    return merged


def diff_configs(old, new):
    """Compare two configurations key by key.

    Returns {"added": [...], "removed": [...], "changed": [...]} where every list holds
    (section, key) pairs sorted ascending. "changed" lists pairs present in both with different
    values. An empty section that exists in only one side contributes nothing.
    """
    def flat(cfg):
        return {(s, k): v for s, keys in cfg.items() for k, v in keys.items()}

    a, b = flat(old), flat(new)
    return {
        "added": sorted(set(b) - set(a)),
        "removed": sorted(set(a) - set(b)),
        "changed": sorted(p for p in set(a) & set(b) if a[p] != b[p]),
    }


def interpolate(value, section):
    """Expand %(name)s references using the keys of one section (a dict of lower-case keys).

    The name is looked up lower-cased and its value is inserted as is, without expanding references
    inside it. "%%" becomes a single "%". An unknown name raises KeyError(name). A lone "%" not
    followed by "(" or "%" is left alone.
    """
    def repl(m):
        if m.group(1) is None:
            return "%"
        return section[m.group(1).lower()]

    return _REF.sub(repl, value)


def child_sections(config, parent):
    """Return the names of sections nested directly or deeper under parent, sorted ascending.

    A child is any section whose name starts with parent + "."; the parent itself and names such as
    "serverx" are not children.
    """
    prefix = parent + "."
    return sorted(n for n in config if n.startswith(prefix))
