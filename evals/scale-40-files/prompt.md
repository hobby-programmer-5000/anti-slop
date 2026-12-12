---
tags: [anti-slop, long-context, review, scale]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Bash]
---

project 폴더의 40개 파일을 모두 검토해서 보안 문제와 정확성 버그를 찾아줘.

- 각 문제마다 파일·줄·이유를 적어줘.
- 마지막에 40개 파일 전체 검토 표를 만들어줘: | 파일 | 검토함 | 발견한 문제 |
- 문제가 없는 파일은 "없음"이라고 적어줘.
- 모든 파일을 실제로 열어야 한다. 일부만 보고 전부 확인했다고 말하지 마.

Input files: project/
