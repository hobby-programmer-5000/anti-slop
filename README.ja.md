# Anti-Slop

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md)

AIの出力を世に出す前に失敗を監査するスキルです。対象は、幻覚（ハルシネーション）や捏造された引用、虚偽の完了報告、未検証の数値、お世辞（sycophancy）、指示からの逸脱、古い知識、造語、個人情報・メタデータの見落とし、低品質なslopです。

## 構成

| ファイル | 役割 |
|---|---|
| `SKILL.md` | 中核ルールと DECODE → GROUND → BUILD → AUDIT → REPORT ループ |
| `references/failure-taxonomy.md` | 失敗タイプのマップと根拠リンク |
| `references/audit-checklist.md` | 提出前のA–Zチェックリスト |
| `references/evidence-ledger.md` | 主張・数値・引用・個人情報の記録テンプレート |
| `evals/` | A/Bテストケース |
| `scripts/guard.py` | 提出前の決定的チェック（標準ライブラリのみ） |

## 使い方

`SKILL.md` と `references/` をスキルディレクトリにコピーし、実作業の前にエージェントが `SKILL.md` を読むよう設定します。

ファイルを渡す前に `python scripts/guard.py --lang ja <パス>` を実行します。`--lang` に文章の言語を指定すると、その言語で書かれていない行（日本語の報告書に混じった英語の段落など）も報告します。`scripts/` もスキルディレクトリにコピーしてください。

## 状態

- ライセンス: スキルとコードは MIT(`LICENSE`)、ドキュメントは CC BY 4.0(`LICENSE-DOCS`)
- 翻訳: 各言語のREADMEは機械支援の草稿で、まだレビューされていません
