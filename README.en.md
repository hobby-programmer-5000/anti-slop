# Anti-Slop

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md)

A skill that audits AI output for failures before it ships: hallucinated and fabricated citations, false completion claims, unverified numbers, sycophancy, instruction drift, stale knowledge, invented terminology, skipped personal-data and metadata review, and low-value slop.

## Layout

| File | Purpose |
|---|---|
| `SKILL.md` | Core rules and the DECODE → GROUND → BUILD → AUDIT → REPORT loop |
| `references/failure-taxonomy.md` | Failure map with evidence links |
| `references/audit-checklist.md` | A–Z pre-submission checklist |
| `references/evidence-ledger.md` | Ledger templates for claims, numbers, citations and PII |
| `scripts/guard.py` | Deterministic pre-delivery checks (standard library only) |
| `evals/` | A/B test cases |

## Install

For Claude Code, copy `SKILL.md`, `references/` and `scripts/` into your user skills folder. It then applies to every project. `evals/` is not needed to use the skill.

```bash
git clone https://github.com/hobby-programmer-5000/anti-slop.git
mkdir -p ~/.claude/skills/anti-slop
cp -r anti-slop/SKILL.md anti-slop/references anti-slop/scripts ~/.claude/skills/anti-slop/
```

To use it in one project only, copy into that project's `.claude/skills/` instead. `anti-slop` shows up in the skill list from the next session. For other agents, put the same files in that agent's skills folder and configure it to read `SKILL.md` before substantive work.

## Usage

The agent calls the skill on its own for research, verification, code review, work involving personal data, and long multi-step tasks. To make sure it is used, say "use the anti-slop skill" in the request.

Run the deterministic checks with `python scripts/guard.py [--lang CODE] [--name NAME]... [--exclude GLOB]... PATH...`. With the language the text must be in, for example `--lang en`, it also reports lines that are not in that language (a Korean paragraph in an English report, an English paragraph in a Korean one). Exclude test fixtures that hold fake personal data, for example `--exclude "*/evals/*"`.

## Scope

The skill covers judgment. The bundled `scripts/guard.py` covers what can be checked deterministically.

| Covered | Where |
|---|---|
| Marking how well facts, numbers and sources were verified; not inventing citations or terms | skill (G2) |
| Reporting completion and coverage honestly, including what was not read | skill (G3) |
| Judging whether personal data or metadata may be shared in context | skill (G4) |
| Judgment under conflicting instructions or social pressure | skill (G5, G6) |
| Mixed scripts, leaked tool-call syntax, placeholders, broken characters | `scripts/guard.py` |
| Lines not written in the language you name (.md and .txt files) | `scripts/guard.py --lang CODE` |
| Personal-data patterns, hidden metadata in .docx/.xlsx/.pptx/.pdf | `scripts/guard.py` (pattern hits FAIL; author fields, comments, hidden sheets are REVIEW) |

Not claimed:

- Higher accuracy on well-specified tasks. In a code-review test (40 modules, 10 planted defects), runs with and without the skill found defects at the same level.
- That the skill is always invoked. The agent decides when to call it.
- Neutralizing special tokens at the rendering boundary. That belongs to the deploying system.
- Counting a model's check of its own work as external verification.


## Status

- License: MIT for the skill and code (`LICENSE`), CC BY 4.0 for documentation (`LICENSE-DOCS`)
- Contributors and roles: `CONTRIBUTORS.md` (owner and Claude)
- Language: `SKILL.md` and `references/` are written in English. Replies follow the prompt's language. In a test without any language instruction, all 11 supported languages got replies in the prompt's language (`evals/lang-*`, one run per language, short chat answers). Long tasks with many tool calls were not tested
- Limits of the language check: without `--lang`, a text written entirely in the wrong language passes. Chat replies are not files, so the script does not see them. On 1,461 labelled blocks in 15 languages (one coding task, text written by one small model) the `--lang` check flagged 1 of 268 final reports wrongly and missed 11 of 287 short lines that had switched language. It is weak on languages outside its list (for example Vietnamese), Spanish inside Italian, and Chinese inside Japanese. Russian is judged by script only and was not in the measured data
- Translations: each localized README is a machine-assisted draft and has not been reviewed. READMEs other than Korean and English do not yet describe the scope
