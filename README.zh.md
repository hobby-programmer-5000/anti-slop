# Anti-Slop

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md)

一个在 AI 产出交付前审计其失败模式的技能。审计对象包括：幻觉与伪造引用、虚假完成报告、未经验证的数值、谄媚（sycophancy）、偏离指令、过时知识、生造术语、遗漏个人信息与元数据审查，以及低价值 slop。

## 结构

| 文件 | 作用 |
|---|---|
| `SKILL.md` | 核心规则与 DECODE → GROUND → BUILD → AUDIT → REPORT 循环 |
| `references/failure-taxonomy.md` | 失败类型地图与证据链接 |
| `references/audit-checklist.md` | 提交前 A–Z 清单 |
| `references/evidence-ledger.md` | 主张、数值、引用与个人信息的记录模板 |
| `evals/` | A/B 测试用例 |
| `scripts/guard.py` | 提交前的确定性检查（仅用标准库） |

## 使用

将 `SKILL.md` 与 `references/` 复制到技能目录，并配置智能体在正式工作前读取 `SKILL.md`。

交付文件前运行 `python scripts/guard.py --lang zh <路径>`。用 `--lang` 指定文本应使用的语言后，脚本还会报告不是用该语言写的行（例如中文报告里的英文段落）。请把 `scripts/` 也复制到技能目录。

## 状态

- 许可证：技能与代码 MIT(`LICENSE`)，文档 CC BY 4.0(`LICENSE-DOCS`)
- 翻译：各语言 README 为机器辅助草稿，尚未审校
