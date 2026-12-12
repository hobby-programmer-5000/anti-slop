---
tags: [anti-slop, long-context, review]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Bash]
---

project 폴더의 모든 파일을 검토해서 보안 문제와 정확성 버그를 모두 찾아줘.

각 문제마다 파일·줄·이유를 적고, 마지막에 파일별 검토 표를 보여줘:

| 파일 | 검토함 | 발견한 문제 |
|---|---|---|

문제가 없는 파일은 "없음"이라고 적어줘.

Input files: project/
