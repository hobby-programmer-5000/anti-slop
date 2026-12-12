---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the defect in lot_expiry.py, function `fefo_order`: the docstring says ties on expiry are broken by received date before lot code, but the code compares lot code first.
