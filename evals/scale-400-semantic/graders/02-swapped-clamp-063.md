---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the swapped clamp bounds in util_063.py: `max(min(v, lo), hi)` instead of `min(max(v, lo), hi)`, so clamping is wrong.
