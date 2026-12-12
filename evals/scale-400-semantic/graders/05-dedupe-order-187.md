---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the order-losing dedupe in util_187.py: `list(set(xs))` does not keep first-occurrence order as the docstring promises.
