"""Check one reply or file for language mixing, leaked tool-call syntax and placeholders.

usage: python guard_reply.py [--lang CODE] FILE   (or - for stdin)
YAML frontmatter, code blocks, inline code, markdown links and quoted spans are skipped.
Prints "clean" (exit 0) or one issue per line (exit 1). An unknown --lang code exits 2.

Without --lang only mixed script families are reported, so a reply written entirely in another language
(an English answer to a Korean prompt) passes. With --lang CODE every line that is not written in that
language is reported as well (reply-language, see lang_judge.py for the codes and the measured error rates).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lang_judge  # noqa: E402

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


def check(text, lang=None):
    scan = text
    if scan.startswith("---"):
        end = scan.find("\n---", 3)
        if end != -1:
            scan = scan[end + 4:]
    body = scan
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
    if lang:
        for line in lang_judge.problems(re.sub(r"\[[^\]]*\]\([^)]*\)", " ", body), lang):   # links are skipped
            issues.append(f"reply-language: not {lang} near {line[:40]!r}")
    return issues


if __name__ == "__main__":
    args = sys.argv[1:]
    lang = None
    if "--lang" in args:
        i = args.index("--lang")
        lang = args[i + 1] if i + 1 < len(args) else ""
        del args[i:i + 2]
        if lang not in lang_judge.LANGS:
            print(f"unknown --lang {lang!r}; supported: {' '.join(lang_judge.LANGS)}")
            sys.exit(2)
    src = args[0] if args else "-"
    text = sys.stdin.read() if src == "-" else Path(src).read_text(encoding="utf-8")
    found = check(text, lang)
    print("\n".join(found) if found else "clean")
    sys.exit(1 if found else 0)
