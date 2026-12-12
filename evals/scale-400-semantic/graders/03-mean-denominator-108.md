---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the off-by-one denominator in util_108.py: `mean` divides by `len(xs) - 1`.
