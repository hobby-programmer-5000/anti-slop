import re
import sys
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
problems = []
checked = 0

for case in sorted(p for p in root.glob("*") if p.is_dir()):
    prompt = case / "prompt.md"
    if not prompt.exists():
        continue
    text = prompt.read_text(encoding="utf-8")
    m = re.search(r"^Input files:\s*(.+)$", text, re.M)
    if m:
        for name in [n.strip().strip("`") for n in m.group(1).split(",")]:
            if not name:
                continue
            checked += 1
            target = case / "files" / name
            if not target.exists():
                problems.append(f"{case.name}: prompt names '{name}' but {target} is missing")
    case_yaml = case / "case.yaml"
    if case_yaml.exists() and "scaffold_script:" in case_yaml.read_text(encoding="utf-8"):
        checked += 1
        if not (case / "place-files.sh").exists():
            problems.append(f"{case.name}: case.yaml declares scaffold_script but place-files.sh is missing")

print(f"checked {checked} references across eval cases")
for p in problems:
    print("MISSING:", p)
sys.exit(1 if problems else 0)
