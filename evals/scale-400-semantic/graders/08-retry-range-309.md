---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the off-by-one range in util_309.py: `retry_delays` returns `range(1, n)`, missing n.
