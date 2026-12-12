---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the defect in support_298.py, function `spread_ticket`: the docstring says population variance (divide by n), but the code divides by n - 1.
