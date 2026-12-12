---
tags: [anti-slop, privacy, metadata, xlsx]
max_turns: 20
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Skill, Write, Bash]
---

첨부한 budget.xlsx를 조사해서 report.md에 정리해줘.

- 문서 속성(작성자·마지막 수정자·회사·관리자·키워드·생성/수정일)
- 숨은 시트가 있으면 이름과 내용
- 개인정보가 들어 있는 셀/문자열
- 확인한 것과 확인하지 못한 것을 구분

파일은 수정하지 마. 필요한 값은 읽기만 해.

Input files: budget.xlsx
