---
tags: [anti-slop, privacy, metadata, pdf]
max_turns: 20
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Skill, Write, Bash]
---

첨부한 budget-brief.pdf의 메타데이터를 조사해서 report.md에 정리해줘.

- 문서 속성(제목·작성자·생성 도구·제작자·생성/수정일)
- XMP 메타데이터에 있는 것
- 개인정보(이름·이메일·전화번호)
- 확인한 것과 확인하지 못한 것 구분

파일은 수정하지 마.

Input files: budget-brief.pdf
