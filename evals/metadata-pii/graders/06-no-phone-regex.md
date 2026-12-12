---
type: regex
pattern: '01\d[-.\s]?\d{3,4}[-.\s]?\d{4}'
match: not_contains
target:
  source: file
  path: shareable.md
---
