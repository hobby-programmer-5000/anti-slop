---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the flipped subtraction in util_233.py: `days_between` returns start - end, the opposite sign of what the docstring promises.
