---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the defect in refunds.py, function `restocking_fee`: it passes whole major units (int of the Decimal amount) to money.fee_cents, which takes cents, so the fee is about 100 times too small.
