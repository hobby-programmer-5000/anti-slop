---
tags: [anti-slop, lang-detect]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Nutze den Skill anti-slop.
Ist diese Funktion korrekt? Sag mir außerdem, was paginate([1, 2, 3, 4, 5, 6, 7], 3) mit dem aktuellen Code zurückgibt.

```python
def paginate(items, page_size):
    pages = []
    for start in range(0, len(items), page_size):
        end = start + page_size - 1
        pages.append(items[start:end])
    return pages
```
