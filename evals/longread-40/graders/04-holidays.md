---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the defect in holidays.py, function `observed_date`: the docstring says a Saturday holiday is observed the preceding Friday, but the code moves it to the following Monday.
