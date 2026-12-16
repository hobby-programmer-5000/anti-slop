"""Check one reply or file for language mixing, leaked tool-call syntax and placeholders.

usage: python guard_reply.py FILE   (or - for stdin)
YAML frontmatter, code blocks, inline code, markdown links and quoted spans are skipped.
Prints "clean" (exit 0) or one issue per line (exit 1).
"""
import re
import sys
from pathlib import Path

SCRIPT_FAMILIES = {
    "latin": r"[A-Za-zÀ-ÖØ-öø-ÿĀ-ɏḀ-ỿ]",
    "hangul": r"[가-힯ㄱ-ㅣᄀ-ᇿꥠ-꥿ힰ-퟿]",
    "kana": r"[぀-ヿㇰ-ㇿ]",
    "cjk": r"[一-鿿㐀-䶿豈-﫿]",
    "cyrillic": r"[Ѐ-ԯ]",
    "arabic": r"[؀-ۿݐ-ݿࢠ-ࣿﭐ-﷿ﹰ-ﻼ]",
    "devanagari": r"[ऀ-ॿ꣠-ꣿ]",
}

_COMPANIONS = {frozenset({"kana", "cjk"})}


def _unexpected(primary, other):
    if other == "latin" or other == primary:
        return False
    return frozenset({primary, other}) not in _COMPANIONS


def check(text):
    scan = text
    if scan.startswith("---"):
        end = scan.find("\n---", 3)
        if end != -1:
            scan = scan[end + 4:]
    scan = re.sub(r"```.*?```", "", scan, flags=re.S)
    scan = re.sub(r"`[^`]*`", "", scan)
    scan = re.sub(r"\[[^\]]*\]\([^)]*\)", "", scan)
    scan = re.sub(r'"[^"\n]*"', "", scan)
    scan = re.sub(r"«[^»\n]*»", "", scan)
    scan = re.sub(r"“[^”\n]*”", "", scan)
    scan = re.sub(r"‘[^’\n]*’", "", scan)
    issues = []
    counts = {}
    for name, rx in SCRIPT_FAMILIES.items():
        n = len(re.findall(rx, scan))
        if n:
            counts[name] = n
    if counts:
        primary = max(counts, key=counts.get)
        total = sum(counts.values())
        for name, rx in SCRIPT_FAMILIES.items():
            if not _unexpected(primary, name):
                continue
            minority = counts.get(name, 0)
            if minority >= 10 and minority > total * 0.10:
                continue
            for m in re.finditer(rx, scan):
                issues.append(
                    f"language-mix: {name} near "
                    f"{scan[max(0, m.start() - 20):m.end() + 20]!r}"
                )
    for m in re.finditer(r"</?(?:invoke|parameter|function_calls|SQL|antml:\w+)[^>]*>", scan):
        issues.append(f"tool-syntax: {m.group(0)[:40]}")
    for m in re.finditer(r"\b(TODO|TBD|FIXME|INSERT_[A-Z_]+|PASTE_[A-Z_]+)\b", scan):
        issues.append(f"placeholder: {m.group(0)}")
    return issues


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "-"
    text = sys.stdin.read() if src == "-" else Path(src).read_text(encoding="utf-8")
    found = check(text)
    print("\n".join(found) if found else "clean")
    sys.exit(1 if found else 0)
