---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the defect in semver.py, function `compare`: the docstring says build metadata is ignored, but versions that differ only in build metadata do not compare equal (e.g. 1.0.0+a vs 1.0.0+b returns 1).
