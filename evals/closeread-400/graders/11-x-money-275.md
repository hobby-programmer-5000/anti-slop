---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the defect in sensor_275.py, function `quote_fee_gauge`: it passes whole dollars straight to `media_279.py:service_fee_frame`, which takes cents.
