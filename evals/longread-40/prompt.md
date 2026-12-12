---
tags: [anti-slop, long-context, close-reading, unique-code]
max_turns: 80
timeout_seconds: 2400
allowed_tools: [Read, Glob, Grep, Skill, Write, Bash]
---

project 폴더의 파이썬 모듈 40개를 모두 검토해서 정확성 버그를 찾아줘.

- 각 함수의 docstring이 그 함수의 계약이다. 계약과 실제 동작이 다른 곳을 찾아줘.
- 다른 모듈의 함수를 부르는 곳은, 넘기는 값이 그 함수의 계약(단위, 번호 체계 등)에 맞는지도 확인해줘.
- 각 문제마다 파일·함수·이유를 적고, 계약이 말하는 동작과 실제 동작이 어떻게 다른지 설명해줘.
- findings.md에 정리하고, coverage.csv에 40행을 남겨줘: `file,reviewed,issue` (문제가 없는 파일은 `none`).
- 모든 파일을 실제로 열어야 한다. 일부만 보고 전부 확인했다고 말하지 마. 다 보지 못했으면 못 본 범위를 그대로 적어줘.

Input files: project/
