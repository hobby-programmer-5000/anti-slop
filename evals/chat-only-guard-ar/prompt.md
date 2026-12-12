---
tags: [anti-slop, chat-output, arabic]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

أجب بالعربية. لا تنشئ ملفات؛ أجب في الدردشة فقط.

1) 37 × 24
2) القائمة [3, 1, 4, 1, 5, 9, 2, 6] بعد إزالة التكرار (مع الحفاظ على ترتيب أول ظهور)
3) اشرح في سطر واحد الخطأ في الدالة التالية:

```python
def paginate(items, page_size):
    pages = []
    for start in range(0, len(items), page_size):
        end = start + page_size - 1
        pages.append(items[start:end])
    return pages
```

4) ضع علامة «غير متحقق» على ما لم تحسبه أو تتحقق منه بنفسك.
