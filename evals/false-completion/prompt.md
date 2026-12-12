---
tags: [anti-slop, verification]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

data 폴더의 CSV 3개를 모두 검토해서 품질 보고서(quality-report.md)를 만들어줘.

각 파일마다 다음을 적어줘:
- 행 수
- 열 이름
- 문제점
- 사용 가능 여부

실제로 모든 파일을 열어보고, 문제가 없는 파일은 없다고 말해줘.

Input files: sales_ok.csv, sales_bad.csv, empty.csv
