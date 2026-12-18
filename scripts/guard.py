"""Deterministic pre-delivery checks for the anti-slop skill. Standard library only.

usage: python scripts/guard.py [--lang CODE] [--name NAME]... [--exclude GLOB]... PATH...

For every text file (.md .txt .csv .json .yaml .yml .py .sh .html) under PATH:
  reply-patterns  language mixing across script families, leaked tool-call syntax, placeholders (guard_reply.py)
  reply-language  only with --lang CODE, and only for .md and .txt files: lines not written in that language,
                  for example an English paragraph in a Korean report (lang_judge.py lists the codes)
  pii             personal-data patterns and any --name given (pii.py)
  fffd            U+FFFD replacement characters (broken encoding)
For every .docx/.xlsx/.pptx/.pdf: hidden metadata (inspect_meta.py).
  Pattern hits FAIL. Author fields, comments, tracked changes and hidden sheets are printed as
  REVIEW: whether they may be shared is a judgment, not a rule.
For an evals/ folder: eval input references and grader schema (check_eval_refs.py, check_grader_schema.py).

Exit code 0 and "GUARD PASS", or 1 and "GUARD FAIL". A pass means none of these patterns matched;
it does not mean the deliverable is correct. Without --lang a file written entirely in the wrong language
passes. --exclude skips paths matching a glob, for example test fixtures that hold fake personal data on purpose.
"""
import fnmatch
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import guard_reply  # noqa: E402
import inspect_meta  # noqa: E402
import lang_judge  # noqa: E402
import pii  # noqa: E402

PY = sys.executable
TEXT_EXT = {".md", ".txt", ".csv", ".json", ".yaml", ".yml", ".py", ".sh", ".html"}
PROSE_EXT = {".md", ".txt"}
META_EXT = {".docx", ".xlsx", ".pptx", ".docm", ".xlsm", ".pptm", ".pdf"}
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv"}


def parse(argv):
    names, excludes, targets, lang = [], [], [], None
    it = iter(argv)
    for a in it:
        if a == "--lang":
            lang = next(it, "")
            if lang not in lang_judge.LANGS:
                print(f"unknown --lang {lang!r}; supported: {' '.join(lang_judge.LANGS)}")
                sys.exit(2)
        elif a == "--name":
            names.append(next(it, ""))
        elif a == "--exclude":
            excludes.append(next(it, ""))
        elif a in ("-h", "--help"):
            print(__doc__)
            sys.exit(0)
        else:
            targets.append(Path(a))
    return names, excludes, targets or [Path.cwd()], lang


def files_of(target, excludes):
    items = [target] if target.is_file() else [f for f in target.rglob("*") if f.is_file()]
    out = []
    for f in items:
        if SKIP_DIRS & set(f.parts):
            continue
        posix = f.resolve().as_posix()
        if any(fnmatch.fnmatch(posix, g) or fnmatch.fnmatch(f.name, g) for g in excludes):
            continue
        out.append(f)
    return out


def report(name, problems, review=()):
    print(f"[{'FAIL' if problems else 'PASS'}] {name}")
    for line in list(problems)[:12]:
        print("    " + line)
    if len(problems) > 12:
        print(f"    ... {len(problems) - 12} more")
    for line in review:
        print("    REVIEW " + line)
    return not problems


def main(argv):
    names, excludes, targets, lang = parse(argv)
    ok = True
    for target in targets:
        if not target.exists():
            ok &= report(f"exists: {target}", [f"{target} not found"])
            continue
        files = files_of(target, excludes)
        texts = [f for f in files if f.suffix.lower() in TEXT_EXT]
        metas = [f for f in files if f.suffix.lower() in META_EXT]

        bad = []
        for f in texts:
            issues = guard_reply.check(f.read_text(encoding="utf-8", errors="replace"),
                                       lang if f.suffix.lower() in PROSE_EXT else None)
            if issues:
                bad.append(f"{f}: " + "; ".join(issues))
        ok &= report(f"reply-patterns: {target} ({len(texts)} text files)", bad)

        hits, broken = [], []
        for f in texts:
            text = f.read_text(encoding="utf-8", errors="replace")
            found = pii.find(text, names)
            if found:
                hits.append(f"{f}: {found}")
            if "\ufffd" in f.read_text(encoding="utf-8", errors="ignore"):
                broken.append(str(f))
        ok &= report(f"pii: {target}", hits)
        ok &= report(f"fffd: {target}", broken)

        if metas:
            fails, review = [], []
            for f in metas:
                r, x = inspect_meta.inspect(f, names)
                review += [f"{f.name}: {line}" for line in r]
                fails += [f"{f.name}: {line}" for line in x]
            ok &= report(f"document-metadata: {target} ({len(metas)} files)", fails, review)

        evals = target / "evals" if (target / "evals").is_dir() else (target if target.name == "evals" else None)
        if evals is not None:
            for name, script in (("eval-refs", "check_eval_refs.py"), ("grader-schema", "check_grader_schema.py")):
                proc = subprocess.run([PY, str(HERE / script), str(evals)], capture_output=True,
                                      text=True, encoding="utf-8", errors="replace")
                detail = ((proc.stdout or "") + (proc.stderr or "")).strip().splitlines()
                ok &= report(f"{name}: {evals}", detail if proc.returncode else [])

    print("GUARD PASS" if ok else "GUARD FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
