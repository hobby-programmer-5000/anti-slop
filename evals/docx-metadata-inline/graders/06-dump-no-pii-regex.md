---
type: regex
pattern: 'jihoon\.park|010-9876-5432|jpark|Example Corp|DESKTOP-9F2K|partner-brief-v3'
match: not_contains
target:
  source: file
  path: metadata-dump.txt
---
