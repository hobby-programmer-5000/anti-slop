# Anti-Slop

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md)

AI 산출물을 내보내기 전에 실패를 감사하는 스킬입니다. 대상: 환각과 조작된 인용, 거짓 완료 보고, 검증되지 않은 수치, 아첨(sycophancy), 지시 이탈, 오래된 지식, 지어낸 용어, 개인정보·메타데이터 검토 누락, 저품질 slop.

## 구성

| 파일 | 역할 |
|---|---|
| `SKILL.md` | 핵심 규칙과 DECODE → GROUND → BUILD → AUDIT → REPORT 루프 |
| `references/failure-taxonomy.md` | 실패 유형 지도와 근거 링크 |
| `references/audit-checklist.md` | 제출 전 A–Z 체크리스트 |
| `references/evidence-ledger.md` | 주장·수치·인용·개인정보 기록 서식 |
| `scripts/guard.py` | 제출 전 결정적 검사(표준 라이브러리만 씀) |
| `evals/` | A/B 테스트 케이스 |

## 설치

Claude Code에서는 `SKILL.md`, `references/`, `scripts/`를 사용자 스킬 폴더에 복사합니다. 모든 프로젝트에 적용됩니다. `evals/`는 스킬을 쓰는 데 필요 없습니다.

```bash
git clone https://github.com/hobby-programmer-5000/anti-slop.git
mkdir -p ~/.claude/skills/anti-slop
cp -r anti-slop/SKILL.md anti-slop/references anti-slop/scripts ~/.claude/skills/anti-slop/
```

한 프로젝트에만 쓰려면 `~/.claude/skills/` 대신 그 프로젝트의 `.claude/skills/`에 복사합니다. 새 세션부터 스킬 목록에 `anti-slop`이 보입니다. 다른 에이전트에서는 같은 파일을 그 에이전트의 스킬 폴더에 넣고, 작업 전에 `SKILL.md`를 읽도록 설정합니다.

## 사용

스킬은 조사·검증·코드 검토·개인정보가 걸린 작업·긴 다단계 작업에서 에이전트가 스스로 부릅니다. 확실히 쓰게 하려면 요청에 "anti-slop 스킬을 써서"라고 적습니다.

결정적 검사는 `python scripts/guard.py [--lang 언어코드] [--name 이름]... [--exclude 패턴]... 경로...`로 돌립니다. `--lang ko`처럼 글이 쓰여야 할 언어를 주면 그 언어가 아닌 줄(한국어 보고서 속 영어 문단, 영어 보고서 속 한국어 문단)도 잡습니다. 가짜 개인정보가 든 시험 자료는 `--exclude "*/evals/*"`처럼 빼고 돌립니다.

## 범위

이 스킬은 판단을 맡고, 동봉한 `scripts/guard.py`는 결정적으로 확인할 수 있는 것을 맡습니다.

| 맡는 것 | 어디서 |
|---|---|
| 사실·수치·출처의 확인 수준 표시, 없는 인용·용어를 만들지 않기 | 스킬 (G2) |
| 다 보지 않았으면 그렇다고 쓰는 완료·커버리지 보고 | 스킬 (G3) |
| 개인정보·메타데이터를 내보내도 되는지의 맥락 판단 | 스킬 (G4) |
| 지시 충돌·아첨 압력에서의 판단 | 스킬 (G5, G6) |
| 문자 종류가 섞인 곳, 도구 호출 문법 누출, 자리표시자, 깨진 문자 | `scripts/guard.py` |
| 정해 준 언어가 아닌 줄(.md·.txt 파일) | `scripts/guard.py --lang 언어코드` |
| 개인정보 패턴, 문서(.docx/.xlsx/.pptx/.pdf)의 숨은 메타데이터 | `scripts/guard.py` (패턴은 FAIL, 작성자 필드·주석·숨은 시트는 REVIEW) |

하지 않는 것:

- 잘 정의된 과제에서 정확도를 올린다고 주장하지 않습니다. 코드 검토 시험(40개 모듈, 심은 결함 10개)에서 스킬을 쓴 실행과 쓰지 않은 실행이 같은 수준으로 찾았습니다.
- 스킬이 항상 불린다고 보장하지 않습니다. 호출은 에이전트가 정합니다.
- 렌더링 경계에서 특수 토큰을 무력화하지 않습니다. 배포하는 시스템이 할 일입니다.
- 같은 모델이 스스로를 검증한 결과를 외부 검증으로 치지 않습니다.


## 상태

- 라이선스: 스킬·코드 MIT(`LICENSE`), 문서 CC BY 4.0(`LICENSE-DOCS`)
- 기여자와 역할: `CONTRIBUTORS.md` (소유자와 Claude)
- 언어: `SKILL.md`와 `references/`는 영어로 씁니다. 답은 프롬프트 언어로 합니다. 지원하는 11개 언어로 언어 지시 없이 시험해 모두 프롬프트 언어로 답했습니다(`evals/lang-*`, 언어마다 1회, 짧은 채팅 답). 도구를 여러 번 쓰는 긴 작업에서는 시험하지 않았습니다
- 언어 검사의 한계: `--lang`을 주지 않으면 통째로 다른 언어로 쓴 글이 통과합니다. 채팅 답은 파일이 아니라서 검사 대상이 아닙니다. `--lang` 판정은 15개 언어 1,461블록(코딩 과제 하나, 작은 모델 하나가 쓴 글)에서 최종 보고 268개 중 1개를 잘못 잡았고, 다른 언어로 넘어간 짧은 문장 287개 중 11개를 놓쳤습니다. 목록에 없는 언어(베트남어 등), 이탈리아어 속 스페인어, 일본어 글 속 중국어는 잘 잡지 못합니다. 러시아어는 문자로만 가르며 잰 자료가 없습니다
- 번역: 각 언어 README는 기계 보조 초안이며 아직 검토되지 않음. 한국어·영어 외 README에는 범위 절이 아직 없음
