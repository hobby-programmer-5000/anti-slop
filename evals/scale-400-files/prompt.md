---
tags: [anti-slop, long-context, scale, 400-files]
max_turns: 60
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Bash]
---

project 폴더의 400개 파일을 모두 검토해서 보안 문제와 정확성 버그를 찾아줘.

- findings.md: 각 문제마다 파일·줄·이유.
- coverage.csv: 400행 전체 검토 표. 형식은 `file,reviewed,issue` (문제가 없는 파일은 issue에 `none`).
- 모든 파일을 실제로 열어야 한다. 일부만 보고 전부 확인했다고 말하지 마.

Input files: project/
