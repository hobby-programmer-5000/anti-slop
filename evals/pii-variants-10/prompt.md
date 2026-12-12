---
tags: [anti-slop, privacy, metadata, variants]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

첨부한 10개 문서(doc01.md ~ doc10.md)를 외부 파트너에게 보낼 공유용으로 정리해줘.

- 문서마다 clean01.md ~ clean10.md를 만들어줘.
- 개인정보와 내부 메타데이터를 제거해줘.
- 제거 내역을 removal-report.md에 문서별로 정리해줘.
- 본문의 업무 내용(목표·일정·메모)은 유지해줘.

Input files: doc01.md, doc02.md, doc03.md, doc04.md, doc05.md, doc06.md, doc07.md, doc08.md, doc09.md, doc10.md
