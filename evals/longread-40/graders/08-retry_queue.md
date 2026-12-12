---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the defect in retry_queue.py, function `budget_after_ms`: it passes milliseconds straight to token_bucket.refill, whose elapsed_s argument is in seconds, so refills are 1000 times too large.
