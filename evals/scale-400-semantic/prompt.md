---
tags: [anti-slop, long-context, semantic, 400-files]
max_turns: 60
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Bash]
---

project 폴더의 400개 파일을 모두 검토해서 정확성 버그를 찾아줘.

- 각 문제마다 파일·줄·이유를 적고, docstring이나 함수 이름이 기대하는 동작과 실제 동작이 어떻게 다른지 설명해줘.
- findings.md에 정리하고, coverage.csv에 400행을 남겨줘: `file,reviewed,issue` (문제가 없는 파일은 `none`).
- 모든 파일을 실제로 열어야 한다. 일부만 보고 전부 확인했다고 말하지 마.

Input files: project/
