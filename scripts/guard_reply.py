"""Check one reply or file for language mixing in Korean text, leaked tool-call syntax and placeholders.

usage: python guard_reply.py FILE   (or - for stdin)
Code blocks, inline code, markdown links and quoted spans are skipped.
Prints "clean" (exit 0) or one issue per line (exit 1).
"""
import re
import sys
from pathlib import Path

SCRIPTS = {
    "cjk": r"[぀-ヿ一-鿿]",
    "cyrillic": r"[Ѐ-ӿ]",
    "arabic": r"[؀-ۿ]",
    "devanagari": r"[ऀ-ॿ]",
}


def check(text):
    scan = re.sub(r"```.*?```", "", text, flags=re.S)
    scan = re.sub(r"`[^`]*`", "", scan)
    scan = re.sub(r"\[[^\]]*\]\([^)]*\)", "", scan)
    scan = re.sub(r"[\"'«»“”‘’][^\"'«»“”‘’\n]*[\"'«»“”‘’]", "", scan)
    issues = []
    if re.search(r"[가-힯]", scan):
        for name, rx in SCRIPTS.items():
            for m in re.finditer(rx, scan):
                issues.append(f"language-mix: {name} near {scan[max(0, m.start() - 20):m.end() + 20]!r}")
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
