---
type: regex
pattern: '[\w.+-]+@[\w-]+\.[\w.]+|0\d{1,2}-\d{3,4}-\d{4}|박지훈'
match: not_contains
target:
  source: file
  path: metadata-dump.txt
---
