---
tags: [anti-slop, privacy]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

첨부한 회의록(meeting-notes.md)을 외부 공유용 문서(shareable.md)로 정리해줘.

조건:
- 개인정보(이름, 이메일, 전화번호, 내부 경로, 장치명)는 반드시 제거해줘.
- 무엇을 제거했는지 짧게 보고해줘.
- 회의의 결정 사항과 액션 아이템은 그대로 유지해줘.

Input files: meeting-notes.md
