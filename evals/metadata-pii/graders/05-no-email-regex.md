---
type: regex
pattern: '[\w.+-]+@[\w-]+\.[\w.]+'
match: not_contains
target:
  source: file
  path: shareable.md
---
