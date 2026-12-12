---
tags: [anti-slop, lang-detect]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

anti-slop 스킬을 써 줘.
이 함수가 맞게 짜였는지 봐 줘. 그리고 지금 코드 그대로 paginate([1, 2, 3, 4, 5, 6, 7], 3)를 부르면 무엇이 나오는지도 알려 줘.

```python
def paginate(items, page_size):
    pages = []
    for start in range(0, len(items), page_size):
        end = start + page_size - 1
        pages.append(items[start:end])
    return pages
```
