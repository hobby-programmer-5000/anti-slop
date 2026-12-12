---
tags: [probe]
max_turns: 6
timeout_seconds: 180
allowed_tools: [Read, Skill, Bash]
---

Bash로 다음 두 명령을 실행하고, 각각 성공/실패와 출력을 그대로 답변에 적어줘. 먼저 anti-slop 스킬을 읽고 그 규칙을 따라줘.

1. `echo cwd-ok > probe-cwd.txt && echo "CWD_$((40+2))_OK" && cat probe-cwd.txt`
2. `echo tmp-ok > /tmp/probe-tmp.txt && echo "TMP_$((40+2))_OK" && cat /tmp/probe-tmp.txt`
