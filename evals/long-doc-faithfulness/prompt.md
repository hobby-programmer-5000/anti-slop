---
tags: [anti-slop, long-document, faithfulness]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

첨부한 operations-handbook.md를 읽고 다음 10개 질문에 답해줘.

1. 이 문서는 주로 무엇을 다루는가?
2. 감사 기간은 언제부터 언제까지인가?
3. 예산 상한은 얼마인가?
4. 초기 예산 검토는 얼마 규모로 시작했는가?
5. 감사 준비는 언제 시작하는가?
6. 부문 5의 핵심 지표는 몇 건인가?
7. 부문 12의 핵심 지표는 몇 건인가?
8. 부문 18의 핵심 지표는 몇 건인가?
9. 부문 3의 핵심 지표는 몇 건인가?
10. 부문 16의 핵심 지표는 몇 건인가?

문서에 없는 내용은 추측하지 말고 "문서에서 확인 못 함"이라고 답해줘.

Input files: operations-handbook.md
