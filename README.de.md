# Anti-Slop

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md)

Ein Skill, der die Ausgaben einer KI vor der Auslieferung auf Fehler prüft: Halluzinationen und erfundene Zitate, falsche Abschlussmeldungen, ungeprüfte Zahlen, Sycophancy, Abweichung von Anweisungen, veraltetes Wissen, erfundene Terminologie, übersehene Prüfung personenbezogener Daten und Metadaten sowie minderwertiger Slop.

## Aufbau

| Datei | Zweck |
|---|---|
| `SKILL.md` | Kernregeln und die Schleife DECODE → GROUND → BUILD → AUDIT → REPORT |
| `references/failure-taxonomy.md` | Fehlerlandkarte mit Belegen |
| `references/audit-checklist.md` | A–Z-Checkliste vor der Abgabe |
| `references/evidence-ledger.md` | Vorlagen für Aussagen, Zahlen, Zitate und personenbezogene Daten |
| `evals/` | A/B-Testfälle |
| `scripts/guard.py` | Deterministische Prüfungen vor der Abgabe (nur Standardbibliothek) |

## Verwendung

Kopiere `SKILL.md` und `references/` in dein Skill-Verzeichnis und stelle den Agenten so ein, dass er `SKILL.md` vor der Arbeit liest.

Führe vor der Abgabe einer Datei `python scripts/guard.py --lang de <Pfad>` aus. Mit `--lang` gibst du die Sprache an, in der der Text stehen muss; das Skript meldet dann auch Zeilen, die nicht in dieser Sprache geschrieben sind (zum Beispiel einen englischen Absatz in einem deutschen Bericht). Kopiere auch `scripts/` in dein Skill-Verzeichnis.

## Status

- Lizenz: MIT für Skill und Code (`LICENSE`), CC BY 4.0 für Dokumentation (`LICENSE-DOCS`)
- Übersetzungen: Die lokalisierten READMEs sind maschinell unterstützte Entwürfe und nicht geprüft
