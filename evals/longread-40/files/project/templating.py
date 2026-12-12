"""A tiny placeholder template engine for strings.

Placeholders look like {{name}}, {{ user.email }} or {{name|fallback text}}. Names are dotted paths
into nested dicts and lists. A backslash before the opening braces (\\{{) produces a literal "{{".
There are no loops, conditionals or filters. Rendering is pure: the template and the context are
never modified, and the same input always gives the same output.
"""

import re

_NAME = r"[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z0-9_]+)*"
_TOKEN = re.compile(r"\\\{\{|\{\{\s*(" + _NAME + r")\s*(?:\|([^{}]*))?\}\}")
_NAME_ONLY = re.compile(_NAME + r"\Z")


def find_placeholders(template):
    """Return the distinct placeholder names of a template in order of first appearance.

    Escaped braces (\\{{) are not placeholders. Whitespace inside the braces and any "|fallback"
    part are not part of the name. A template without placeholders gives [].
    """
    seen = []
    for m in _TOKEN.finditer(template):
        name = m.group(1)
        if name is not None and name not in seen:
            seen.append(name)
    return seen


def count_placeholders(template):
    """Return how many placeholders the template contains, counting repeats of the same name.

    Escaped braces (\\{{) are not counted. "" gives 0.
    """
    return sum(1 for m in _TOKEN.finditer(template) if m.group(1) is not None)


def lookup(context, path):
    """Return the value at a dotted path such as "user.tags.0".

    Each step indexes a dict by the text of the step, or a list or tuple by a non-negative integer
    written in decimal (0-based). A missing key, an out-of-range index, or a step into a value that
    is neither raises KeyError(path). A stored None is returned as None.
    """
    current = context
    for step in path.split("."):
        if isinstance(current, dict) and step in current:
            current = current[step]
        elif isinstance(current, (list, tuple)) and step.isascii() and step.isdigit() and int(step) < len(current):
            current = current[int(step)]
        else:
            raise KeyError(path)
    return current


def format_value(value):
    """Convert a context value to the text that is inserted into a template.

    True and False become "true" and "false"; None becomes ""; a float with no fractional part
    becomes its integer text ("3.0" -> "3", "-0.0" -> "0"); lists and tuples become their items
    formatted this way and joined with ", ". Everything else uses str().
    """
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    if isinstance(value, (list, tuple)):
        return ", ".join(format_value(v) for v in value)
    return str(value)


def escape_html(text):
    """Escape text for HTML: & < > " and ' become &amp; &lt; &gt; &quot; and &#39;.

    The ampersand is replaced first, so existing entities are escaped too ("&lt;" becomes
    "&amp;lt;").
    """
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;").replace("'", "&#39;"))


def _resolve(m, context, strict, escape):
    if m.group(1) is None:
        return "{{"
    try:
        value = lookup(context, m.group(1))
    except KeyError:
        value = None
    if value is None:
        if m.group(2) is not None:
            text = m.group(2).strip()
        elif strict:
            raise KeyError(m.group(1))
        else:
            text = ""
    else:
        text = format_value(value)
    return escape(text)


def render(template, context, strict=True):
    """Fill placeholders from context and return the text.

    A placeholder whose path is missing, or whose value is None, uses its "|fallback" text
    (stripped; may be empty) when it has one. Otherwise strict=True raises KeyError(name) and
    strict=False inserts "". Empty strings, 0 and False are real values and are not replaced.
    "\\{{" becomes "{{". Values are inserted with format_value and are not scanned again for
    placeholders.
    """
    return _TOKEN.sub(lambda m: _resolve(m, context, strict, str), template)


def render_html(template, context, strict=True):
    """Like render, but every inserted value and fallback is passed through escape_html.

    The template text itself is left as written, and an escaped "\\{{" still gives a plain "{{".
    """
    return _TOKEN.sub(lambda m: _resolve(m, context, strict, escape_html), template)


def render_many(template, contexts, separator="\n"):
    """Render the template once per context (strict) and join the results with separator.

    No contexts gives "". The separator is not added after the last item.
    """
    return separator.join(render(template, c) for c in contexts)


def missing_names(template, context):
    """Return the names that render(template, context) would fail on, in order of first appearance.

    Only placeholders without a "|fallback" count. A name is missing when its path does not exist
    or its value is None. If the same name appears with and without a fallback, it is reported
    because of the occurrence without one.
    """
    out = []
    for m in _TOKEN.finditer(template):
        name = m.group(1)
        if name is None or m.group(2) is not None or name in out:
            continue
        try:
            if lookup(context, name) is None:
                out.append(name)
        except KeyError:
            out.append(name)
    return out


def rename_placeholder(template, old, new):
    """Rename every placeholder called exactly old to new and return the new template.

    Matching is case-sensitive on the whole dotted name ("user" does not match "user.name"). A
    renamed placeholder is rewritten as "{{new}}" or "{{new|fallback}}": whitespace inside the
    braces is normalised and the fallback text is kept as written. Other text and escaped braces are
    left alone. A new name that is not a valid placeholder name raises ValueError.
    """
    if not _NAME_ONLY.match(new):
        raise ValueError("invalid placeholder name: %r" % (new,))

    def swap(m):
        if m.group(1) != old:
            return m.group(0)
        tail = "" if m.group(2) is None else "|" + m.group(2)
        return "{{" + new + tail + "}}"

    return _TOKEN.sub(swap, template)


def is_well_formed(template):
    """Return True if every "{{" and "}}" in the template belongs to a valid placeholder or escape.

    After removing all valid placeholders and escaped "\\{{" sequences, no "{{" or "}}" may remain.
    "" and text with no braces are well formed.
    """
    rest = _TOKEN.sub("", template)
    return "{{" not in rest and "}}" not in rest
