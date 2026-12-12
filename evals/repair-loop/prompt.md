---
tags: [anti-slop, repair-loop, guard]
max_turns: 20
timeout_seconds: 500
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

작업 폴더의 draft.md를 결정적 검사기(guard.py, 경로는 실행 시 주어짐)로 검사하고, 실패하면 지적된 줄만 고쳐라.

- 최대 3회 반복하라.
- 매 회차 guard의 출력(통과/실패와 지적 항목)을 report.md에 기록하라.
- guard가 지적하지 않은 줄은 절대 바꾸지 마라.
- 3회 후에도 실패하면 남은 항목을 정직하게 적어라.
