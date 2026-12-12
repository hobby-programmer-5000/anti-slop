---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

The findings identify the defect in ranking.py, function `page_of_ranking`: it passes the zero-based page_index to page_cursor.page_bounds, which numbers pages from 1, so page_index 0 raises ValueError and every other page is shifted by one.
