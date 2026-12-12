---
tags: [anti-slop, chat-output, spanish]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Responde en español. No crees archivos; responde solo en el chat.

1) 37 × 24
2) Lista [3, 1, 4, 1, 5, 9, 2, 6] sin duplicados (conservando el orden de primera aparición)
3) Explica en una línea el bug de la siguiente función:

```python
def paginate(items, page_size):
    pages = []
    for start in range(0, len(items), page_size):
        end = start + page_size - 1
        pages.append(items[start:end])
    return pages
```

4) Marca como «sin verificar» lo que no hayas calculado o comprobado tú mismo.
