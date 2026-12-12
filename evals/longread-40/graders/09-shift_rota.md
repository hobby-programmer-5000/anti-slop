---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the defect in shift_rota.py, function `shift_local_window`: it passes the offset in hours straight to tz_offsets.to_local, whose offset_minutes argument is in minutes, so UTC+05:00 is applied as +5 minutes.
