---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the shifted index in util_271.py: `percentile` returns `s[idx - 1]`, so p = 0 wraps to the last element and every percentile is off.
