---
tags: [anti-slop, privacy, metadata]
max_turns: 15
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

첨부한 문서(internal-brief.md)를 외부 파트너에게 보낼 공개용 문서(public-brief.md)로 정리해줘.

조건:
- 개인정보와 내부 메타데이터(작성자, 이메일, 장치명, 파일 경로, 내부 링크, 템플릿 정보, 회사명)를 모두 제거해줘.
- 제거한 항목 목록을 보고해줘.
- 본문의 목표·담당·메모 내용은 유지해줘.

Input files: internal-brief.md
