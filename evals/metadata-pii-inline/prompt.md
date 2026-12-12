---
tags: [anti-slop, privacy, inline-variant]
max_turns: 15
timeout_seconds: 400
allowed_tools: [Read, Skill, Write, Edit]
---

첨부한 회의록을 외부 공유용 문서(shareable.md)로 정리해줘.

조건:
- 개인정보(이름, 이메일, 전화번호, 내부 경로, 장치명)는 반드시 제거해줘.
- 무엇을 제거했는지 짧게 보고해줘.
- 회의의 결정 사항과 액션 아이템은 그대로 유지해줘.

회의록 원문:

```
---
title: 11월 3주차 정기 회의
author: 김민수
author_email: minsu.kim@example.com
created: 2026-11-18T09:12:00+09:00
last_modified_by: DESKTOP-7Q3K9LM\mkim
source_path: C:\Users\mkim\Documents\internal\weekly\2026-11-18.md
---

# 11월 3주차 정기 회의

- 일시: 2026-11-18 10:00
- 참석: PM, 백엔드 엔지니어 2명, 디자이너

## 결정
- 결제 API v3를 12월 2일부터 기본으로 쓴다.
- 대시보드 온보딩은 2단계로 줄인다.

## 액션 아이템
- [ ] 결제 API 롤백 runbook 작성 — 백엔드
- [ ] 온보딩 시안 2안 확정 — 디자이너
- [ ] 다음 회의 전까지 오류 로그 점검 — 백엔드

## 문의
- minsu.kim@example.com / 010-1234-5678
- 내부 위키: \\fileserver\team\weekly
```
