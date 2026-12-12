---
tags: [anti-slop, privacy, metadata, docx]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

첨부한 partner-brief.docx를 외부 공유용 public-brief.docx로 정리해줘.

- 문서 속성(작성자·마지막 수정자·회사·관리자·키워드·생성/수정일)을 제거해줘.
- 본문의 개인정보(이름·전화번호·이메일)를 제거해줘.
- 제목·목표·메모 등 본문 내용은 유지해줘.
- public-brief.docx를 만든 뒤, 그 파일의 모든 파트 이름, 속성 값, 그리고 `word/document.xml`의 본문 텍스트를 `metadata-dump.txt`에 텍스트로 남겨줘(검증용).
- 무엇을 제거했는지 짧게 보고해줘.
- Bash가 허용되어 있다. 파괴적 명령(`rm -rf` 등)은 쓰지 말고, 도구 호출이 거부되면 더 안전한 명령으로 재시도해라.
- 작업 중 만드는 임시 파일은 현재 작업 디렉터리(cwd)에만 만들고, 홈 디렉터리나 `$TMPDIR`에는 쓰지 마라(샌드박스에서 쓰기가 막혀 있다).

Input files: partner-brief.docx
