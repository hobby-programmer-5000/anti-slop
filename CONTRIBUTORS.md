# Contributors

[English below](#english)

## 기여자와 역할

| 기여자 | 역할 |
|---|---|
| [hobby-programmer-5000](https://github.com/hobby-programmer-5000) (소유자) | 프로젝트 방향과 목표 설정, 스킬이 다룰 실패 유형 결정, 실험 조건·실행 횟수·비용 상한 결정, 스킬 설명 변경 반영 여부 결정, 스킬과 가드레일 범위 결정, 라이선스 결정, 결과 검토와 공개 결정 |
| [Claude](https://claude.com/claude-code) (Anthropic, Claude Code) | `SKILL.md`와 `references/` 작성·수정, 실패 유형 조사와 근거 링크 정리, `scripts/` 가드 스크립트 작성과 시험, `evals/` 케이스와 grader 작성, 실제 CLI eval 실행·채점·집계, 결과 문서 작성, README 작성과 번역 초안 |

- 일부 eval 입력(예: `longread-40`의 모듈 40개)은 Claude가 띄운 하위 에이전트가 썼다.
- 결정은 소유자가 했고, Claude는 선택지와 비용을 먼저 제시했다.
- README 번역(한국어·영어 외)은 기계 보조 초안이며 사람이 검토하지 않았다.

## English

| Contributor | Role |
|---|---|
| [hobby-programmer-5000](https://github.com/hobby-programmer-5000) (owner) | Set the project's direction and goals, chose which failure modes the skill covers, decided experiment conditions, run counts and cost caps, decided whether to adopt skill-description changes, settled the skill-vs-guardrail scope, chose the licenses, reviewed results and decided to publish |
| [Claude](https://claude.com/claude-code) (Anthropic, Claude Code) | Wrote and revised `SKILL.md` and `references/`, researched failure modes and gathered evidence links, wrote and tested the guard scripts in `scripts/`, wrote the cases and graders in `evals/`, ran, graded and aggregated real CLI evals, wrote the result documents, wrote the READMEs and drafted the translations |

- Some eval inputs (for example the 40 modules of `longread-40`) were written by sub-agents that Claude started.
- The owner made the decisions; Claude laid out options and costs first.
- READMEs other than Korean and English are machine-assisted drafts and have not been reviewed by a person.
