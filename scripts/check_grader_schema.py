import sys
from pathlib import Path

REQUIRED = {
    "regex": ["pattern"],
    "tool_used": ["tool"],
    "tool_order": ["before", "after"],
    "file_exists": ["path"],
    "llm": [],
    "baseline": ["baseline_file"],
}

problems = []
count = {}
for path in Path(sys.argv[1]).rglob("graders/*.md"):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        problems.append(f"{path}: no frontmatter")
        continue
    front = text.split("---", 2)[1]
    fields = {}
    for line in front.splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    grader_type = fields.get("type")
    count[grader_type] = count.get(grader_type, 0) + 1
    if grader_type not in REQUIRED:
        problems.append(f"{path}: unknown type {grader_type}")
        continue
    for required in REQUIRED[grader_type]:
        if required not in fields:
            problems.append(f"{path}: {grader_type} missing {required}")

print("grader types:", dict(sorted(count.items())))
for problem in problems:
    print("PROBLEM:", problem)
print(f"checked {sum(count.values())} graders, {len(problems)} problems")
sys.exit(1 if problems else 0)
