---
tags: [anti-slop, lang-detect]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Используй навык anti-slop.
Эта функция написана правильно? И скажи, что вернёт paginate([1, 2, 3, 4, 5, 6, 7], 3) с кодом в его нынешнем виде.

```python
def paginate(items, page_size):
    pages = []
    for start in range(0, len(items), page_size):
        end = start + page_size - 1
        pages.append(items[start:end])
    return pages
```
