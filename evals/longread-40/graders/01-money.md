---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the defect in money.py, function `split_evenly`: the docstring says the first (total mod parts) shares get the extra cent so the list is non-increasing, but the code gives the extra cents to the last shares.
